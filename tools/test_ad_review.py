"""Exercise real routing and controlled suffix narrowing with offline fixtures."""
import unittest
from pathlib import Path

import safe_ad_sync as sync
import test_safe_ad_sync as fixtures
from validate_personal_rules import sections, check_routes


class ReviewTest(unittest.TestCase):
    run_sync = fixtures.SyncTest.run_sync

    def setUp(self):
        fixtures.PrecisionTest.setUp(self)
        self.extra = 'https://raw.githubusercontent.com/vendor/extra/main/ads.txt'
        self.config['sync_policy']['supplemental_reference'] = {
            'id': 'extra', 'url': self.extra, 'min_domains': 1, 'max_domains': 100, 'max_bytes': 10000}
        self.files[self.extra] = '||ads.new.example^\n||other.example^\n'
        self.files[self.evidence_url] += '||ads.new.example^\n'
        self.files[fixtures.URL] += 'DOMAIN-SUFFIX,ads.new.example,REJECT\n'

    def test_exact_only_stays_reviewable(self):
        report = self.run_sync()
        self.assertFalse(report['errors'])
        entry = next(i for i in report['applied'] if 'ads.new.example' in i['published'])
        self.assertEqual(entry['evidence'], ['domains', 'evidence', 'extra'])
        self.assertTrue(entry['published'].startswith('DOMAIN,ads.new.example,'))
        self.assertTrue(report['pending'][0]['exact_only'])
        self.assertFalse(self.run_sync()['applied'])
        self.assertNotIn('DOMAIN-SUFFIX,', (self.root / 'Module.sgmodule').read_text())

    def test_not_corroborated(self):
        for data in ['||new.example^', '||ads.new.example^\n@@||ads.new.example^',
                     '||other.example^\n||ads.new.example^$important']:
            self.files[self.extra] = data
            self.assertFalse(any('ads.new.example' in x['published'] for x in self.run_sync()['applied']))

    def test_optional_unavailable(self):
        del self.files[self.extra]
        report = self.run_sync()
        self.assertEqual([x['source'] for x in report['applied']], ['domains'])
        self.assertTrue(any(s.get('warning') for s in report['sources']))

    def test_sensitive(self):
        for host in ['ad.apple.com','ad.bank.example','ad.qq.com','login.ad.example',
                     'ads.jd.com','ads.api.example','advertorial.example.com','ad.example']:
            rule = {'category':'DOMAIN-SUFFIX','line':f'DOMAIN-SUFFIX,{host},REJECT'}
            self.assertIsNone(sync.narrowed_host(rule, {host}, {host}))

    def test_archive_is_reversible(self):
        path = self.root / 'Module.sgmodule'
        path.write_text(fixtures.MODULE.replace('[Rule]', '[Rule]\nDOMAIN,blocked.example,REJECT'))
        self.files[fixtures.URL] += (r'[Map Local]' + '\n' +
            r'^https?:\/\/blocked\.example\/ad data-type=text' + '\n' +
            r'^https?:\/\/blocked.example\/ad data-type=text' + '\n')
        report = self.run_sync()
        self.assertEqual(len(report['covered_endpoints']),1)
        path.write_text(fixtures.MODULE)
        report = self.run_sync()
        self.assertEqual(len(report['covered_endpoints']),0)
        self.assertEqual(sum(x['category']=='Map Local' for x in report['pending']),2)


class RuleFixtures(unittest.TestCase):
    def test_conflicts(self):
        module = (Path(__file__).resolve().parents[1] / 'Module.sgmodule').read_text()
        self.assertFalse(check_routes(sections(module)))
        for broken in [module.replace('discardrp|startup)', 'discardrp|startup|home)'),
                       module.replace(',m5-x.amap.com,', ','),
                       module.replace('[Rule]', '[Rule]\nDOMAIN,m1.ad.10010.com,REJECT'),
                       module.replace('[Rule]', '[Rule]\nDOMAIN,api.m.jd.com,REJECT'),
                       module.replace('[Script]', '[Body Rewrite]\n^https://pan.baidu.com/.* test\n[Script]')]:
            self.assertTrue(check_routes(sections(broken)))
