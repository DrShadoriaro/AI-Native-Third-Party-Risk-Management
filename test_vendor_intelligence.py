import unittest
from vendor_intelligence import tier,extract_metadata,draft
class VendorTests(unittest.TestCase):
    def test_tiers(self):
        self.assertEqual(tier(dict(sensitive_data=False,privileged_access=True,critical_service=False)),'high')
        self.assertEqual(tier({}),'unclassified')
    def test_missing(self):
        self.assertFalse(extract_metadata('')['period_valid'])
    def test_period(self):
        self.assertTrue(extract_metadata('Report period start: 2025-01-01\nReport period end: 2025-12-31')['period_valid'])
    def test_manual(self):
        self.assertEqual(draft({},'fictional')['vendor_approval'],'not granted')
        self.assertEqual(len(draft({},'fictional')['follow_up']),3)
