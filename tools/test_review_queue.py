import json
import unittest
from pathlib import Path

import review_queue as q
import safe_ad_sync as sync
import test_safe_ad_sync as fixtures


class QueueTest(unittest.TestCase):
    run_sync = fixtures.SyncTest.run_sync

    def setUp(self):
        fixtures.SyncTest.setUp(self)
        (self.root / "tools").mkdir()
        self.policy = self.root / "tools/review_policy.json"
        self.policy.write_text('[]')
        self.config['sync_policy']['content_review'] = True
        self.line = 'DOMAIN-SUFFIX,assets.example,REJECT'
        self.files[fixtures.URL] += self.line + "\n"

    def approve(self, item, kind, required=()):
        self.policy.write_text(json.dumps([{"ids": [q.identity(item)], "decision": kind,
                                             "note": "review", "requires": list(required)}]))

    def test_changed_line_and_policy_removal(self):
        first = self.run_sync()
        self.assertEqual(len(first["new_review_ids"]), 1)
        item = first["pending"][0]
        self.approve(item, "skip")
        self.assertFalse(self.run_sync()["pending"])
        self.assertFalse(self.run_sync()["new_review_ids"])
        self.policy.write_text('[]')
        self.assertEqual(len(self.run_sync()["pending"]), 1)
        self.approve(item, "skip")
        self.files[fixtures.URL] = self.files[fixtures.URL].replace("assets.", "assets2.")
        self.assertEqual(len(self.run_sync()["new_review_ids"]), 1)
        unchanged = self.run_sync()
        self.assertEqual(len(unchanged["pending"]), 1)
        self.assertFalse(unchanged["new_review_ids"])

    def test_local_change_reopens(self):
        item = self.run_sync()["pending"][0]
        local = 'DOMAIN,ads.old.example,REJECT,extended-matching,pre-matching'
        self.approve(item, "covered", [q.digest(local)])
        self.assertEqual(self.run_sync()["review_archive"][0]["decision"], "covered")
        self.files[fixtures.URL] = '[Rule]\nDOMAIN,business.example,REJECT\n' + self.line + '\n'
        (self.root / 'Module.sgmodule').write_text(fixtures.MODULE)
        changed = self.run_sync()
        self.assertIn(q.identity(item), changed['new_review_ids'])

    def test_same_location_new_script(self):
        self.config["upstream_scripts"] = [{"id": "js", "url": fixtures.SCRIPT}]
        self.files[fixtures.SCRIPT] = 'first'
        first = self.run_sync()
        item = next(x for x in first["pending"] if x["source"] == "js")
        self.approve(item, "skip")
        again = self.run_sync()
        self.assertFalse(any(x["source"] == "js" for x in again['pending']))
        self.files[fixtures.SCRIPT] = 'second'
        changed = self.run_sync()
        self.assertEqual(len(changed['new_review_ids']), 1)
        self.assertNotIn(q.identity(item),changed['new_review_ids'])

    def test_source_failure_keeps_memory(self):
        item = self.run_sync()['pending'][0]
        self.approve(item, "skip")
        self.run_sync()
        saved = self.files.pop(fixtures.URL)
        failed = self.run_sync()
        self.assertEqual(failed["status"], "sync_failed")
        self.assertEqual(failed["review_archive"][0]['review_id'],q.identity(item))
        self.files[fixtures.URL] = saved
        self.assertFalse(self.run_sync()['new_review_ids'])

    def test_retirement_needs_decision(self):
        self.run_sync()
        self.files[fixtures.URL] = "[Rule]\nDOMAIN,business.example,REJECT\n" + self.line + '\n'
        result = self.run_sync()
        self.assertTrue(any(x['reason'].startswith('上游已删除') for x in result['pending']))

    def test_initial_migration_keeps_all(self):
        self.config['sync_policy']['content_review'] = False
        first = self.run_sync()
        self.config['sync_policy']['content_review'] = True
        now = self.run_sync()
        self.assertEqual(len(first["pending"]), len(now["review_archive"]))
        self.assertFalse(now["pending"])

    def test_duplicate_decision_rejected(self):
        item = self.run_sync()['pending'][0]
        self.approve(item,"skip")
        self.policy.write_text(json.dumps(json.loads(self.policy.read_text()) * 2))
        with self.assertRaises(ValueError):
            self.run_sync()


class SafetyTest(unittest.TestCase):
    def test_ads_only(self):
        root = Path(__file__).resolve().parents[1]
        items = sync.sections((root / 'Module.sgmodule').read_text())
        for host in ('splashqqlive.gtimg.com','splashimgbssdl.yun.kugou.com',
                     'adsfile.bssdlbig.kugou.com','adsfs.oppomobile.com','mobilead.kuwo.cn'):
            self.assertIn(f'DOMAIN,{host},REJECT,extended-matching,pre-matching', items["Rule"])
            self.assertFalse(any(r.startswith(('DOMAIN-SUFFIX,'+host+',','DOMAIN-KEYWORD,'+host+','))
                                 for r in items["Rule"]))
