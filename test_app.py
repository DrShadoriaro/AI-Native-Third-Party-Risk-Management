import unittest
from app import validate,review,assess
class Tests(unittest.TestCase):
 def test_manual(self): self.assertTrue(all(x['status']=='unknown' for x in assess('sample')))
 def test_fabricated_quote(self): self.assertEqual(validate([{'control':'access','status':'supported','quote':'fake'}],'real')[0]['status'],'unknown')
 def test_valid_quote(self): self.assertEqual(validate([{'control':'access','status':'supported','quote':'MFA'}],'MFA')[0]['status'],'supported')
 def test_review(self):
  with self.assertRaises(ValueError): review([],{},'','sample')
  self.assertEqual(review([],{'access':'supported','logging':'gap','incident':'unknown'},'analyst','sample')['vendor_approval'],'not granted')
if __name__=='__main__': unittest.main()
