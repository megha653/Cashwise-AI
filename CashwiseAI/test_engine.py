import unittest
from engine import forecast
class Tests(unittest.TestCase):
    def test_stress(self):
        t,m=forecast('Cafe',10000,70000,25000,45000,20000,0,100)
        self.assertEqual(m['decision'],'WITHHOLD');self.assertEqual(m['safe_to_spend'],0);self.assertEqual(len(t),30)
    def test_positive(self):
        _,m=forecast('Cafe',500000,1000,1000,1000,1000)
        self.assertEqual(m['decision'],'HUMAN REVIEW')
if __name__=='__main__': unittest.main()
