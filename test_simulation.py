import unittest
from simulation import simulate,compare,export,REFERENCE
class SimulationTests(unittest.TestCase):
    def test_reference(self):
        self.assertEqual(compare(simulate('reference')[1],REFERENCE)['agreement'],1)
    def test_fabrication(self):
        r=compare(simulate('fabricated citation')[1],REFERENCE)
        self.assertEqual(r['unknown'],1)
        self.assertEqual(r['false_assurance'],0)
    def test_semantic_error(self):
        r=compare(simulate('semantic error')[1],REFERENCE)
        self.assertEqual(r['false_assurance'],1)
        self.assertAlmostEqual(r['agreement'],2/3)
    def test_export(self):
        r=export('semantic error',REFERENCE,'fictional reviewer')
        self.assertEqual(r['review']['vendor_approval'],'not granted')
        self.assertEqual(len(r['review']['remediation']),1)
        self.assertEqual(r['mode'],'simulation_not_model_performance')
    def test_invalid_scenario(self):
        with self.assertRaises(ValueError): simulate('invalid')
