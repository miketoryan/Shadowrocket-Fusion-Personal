import unittest
from unittest.mock import patch
import extended_ads as ext
import test_safe_ad_sync as fixtures
import safe_ad_sync as sync

BASE = "https://raw.githubusercontent.com/vendor/repo/main/"
URL = BASE + "startup.module"
JS = BASE + "app.js"
REF = BASE + "reference.txt"
A, B = BASE + "dns.txt", BASE + "lite.txt"
NEW = "DOMAIN,ads.fresh.example,REJECT,extended-matching,pre-matching"
RULE = "^https://example.org/ads - reject"


class ExtensionTests(unittest.TestCase):
    run_sync = fixtures.SyncTest.run_sync

    def setUp(self):
        fixtures.SyncTest.setUp(self)
        (self.root / "tools").mkdir()
        (self.root / "tools/review_policy.json").write_text("[]")
        self.config["sync_policy"] = dict(content_review=True,
            cross_reference=dict(id="primary", url=A, min_domains=1, max_domains=100),
            supplemental_reference=dict(id="extra", url=B, min_domains=1, max_domains=100, max_bytes=5000))
        self.config["extended_sources"] = [
            dict(id=sid, url=url, tier=tier) for sid, url, tier in (
                ("focus", URL, "focus"), ("js", JS, "focus"),
                ("anti", ext.ANTI, "reference"), ("ref", REF, "reference"))]
        dns = "||ads.fresh.example^\n||ads.old.example^\n||ads.jd.com^\n"
        self.files.update({A:dns, B:dns, URL:"[Rule]\nDOMAIN,ads.old.example,REJECT\n",
                           JS:"//" + "a"*100 + "\n$done({});", REF:"[Rule]\n",
                           ext.ANTI:dns+"".join("||a%d.example^\n"%i for i in range(30000))})
        self.files[fixtures.URL] = "[Rule]\nDOMAIN,other.example,REJECT\n"
        (self.root/"Module.sgmodule").write_text(fixtures.MODULE.replace("[Rule]",self.files[fixtures.URL]))
        first = self.run_sync()
        self.assertFalse(first["applied"] or first["pending"] or first["errors"])

    def module(self):
        return (self.root/"Module.sgmodule").read_text()

    def test_approved_once_then_retirement_review(self):
        self.files[URL] += NEW+"\n"
        self.assertEqual(len(self.run_sync()["applied"]),1)
        self.assertFalse(self.run_sync()["applied"])
        self.files[URL] = self.files[URL].replace(NEW,"")
        self.assertIn("上游已删除",self.run_sync()["pending"][0]["reason"])
        self.assertEqual(self.module().count(NEW),1)

    def test_evidence_must_be_current_and_exact(self):
        self.files[URL] += NEW+"\n"
        dns = self.files.pop(ext.ANTI)
        self.assertFalse(self.run_sync()["applied"])
        self.files[ext.ANTI] = dns + "@@||fresh.example^\n"
        self.assertFalse(self.run_sync()["applied"])
        self.files[ext.ANTI] = dns
        self.files[B] = "||fresh.example^\n"
        self.assertFalse(self.run_sync()["applied"])
        self.files[B] = self.files[A]
        self.assertEqual(len(self.run_sync()["applied"]),1)

    def test_no_suffix_protected_script_or_reference_import(self):
        self.files[REF] += NEW+"\n"
        self.files[URL] += "DOMAIN,ads.jd.com,REJECT\nDOMAIN-SUFFIX,ads.fresh.example,REJECT\n[Script]\n"+NEW+"\n[MITM]\nhostname = api.test\n"
        self.files[JS] += "\n// changed"
        result = self.run_sync()
        self.assertFalse(result["applied"])
        self.assertEqual({x["category"] for x in result["pending"]},{"DOMAIN","MITM","Script body"})
        self.assertFalse(self.run_sync()["new_review_ids"])

    def test_comments_and_failure_recovery(self):
        self.files[URL] += "# new date\n"
        r = self.run_sync()
        self.assertEqual(r["status"],"no_upstream_changes")
        self.assertTrue(next(x for x in r["sources"] if x["id"]=="focus")["metadata_only"])
        self.files[URL] += "[URL Rewrite]\n"+RULE+"\n"
        first = self.run_sync()["pending"][0]
        good = self.files.pop(URL)
        r = self.run_sync()
        self.assertFalse(r["errors"])
        self.assertEqual(r["pending"][0]["review_id"],first["review_id"])
        self.files[URL] = good
        self.assertFalse(self.run_sync()["new_review_ids"])

    def test_failed_validation_retries_candidate(self):
        self.files[URL] += NEW+"\n"
        result = self.run_sync(check=lambda *_: self.fail("deliberate validator failure"))
        self.assertEqual(result["status"],"sync_failed")
        self.assertNotIn(NEW,self.module())
        self.assertEqual(len(self.run_sync()["applied"]),1)

    def test_optional_outage_does_not_block_core(self):
        del self.files[JS]
        self.files[fixtures.URL] += NEW+"\n"
        self.assertEqual(len(self.run_sync()["applied"]),1)

    def test_foreign_url_never_fetched(self):
        bad = dict(id="bad",url="https://example.org/a",tier="focus")
        with patch("safe_ad_sync.fetch_text") as fn:
            self.assertIn("error",ext.collect([bad],{},fn,"now")[0][0])
            fn.assert_not_called()

    def test_validation_rollback_replaces_publication_in_history(self):
        self.files[URL] += NEW+"\n"
        before = self.module()
        self.assertTrue(self.run_sync()["applied"])
        (self.root/"Module.sgmodule").write_text(before)
        sync.record_failure(self.root,"test rollback")
        status = (self.root/"reports/status.md").read_text()
        self.assertIn("发布 0 次，共 0 条，失败 1 次",status)

    def test_failed_version_diagnostic(self):
        (self.root/"scripts").mkdir()
        (self.root/"scripts/demo.js").write_text("demo\n")
        url = "https://raw.githubusercontent.com/miketoryan/Shadowrocket-Fusion-Personal/main/scripts/demo.js?v=old"
        (self.root/"Module.sgmodule").write_text(self.module()+"\n# "+url+"\n")
        sync.record_failure(self.root,"validation failed")
        self.assertIn("demo.js，应为 "+sync.sha("demo")[:16], (self.root/"reports/status.md").read_text())
