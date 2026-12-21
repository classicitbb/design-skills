import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"skills"/"kitchen-design"/"scripts"))
from check_clearances import check

class ClearanceTests(unittest.TestCase):
    def row(self,m=1219,t=1219,**extra):
        return dict(id="A",measured_mm=m,minimum_mm=t,basis="project ergonomic target",measurement_verified=True,criterion_applicable=True,**extra)
    def test_equal_pass(self): self.assertEqual(check([self.row()])[0]["status"],"PASS")
    def test_narrow_fail(self): self.assertEqual(check([self.row(1100)])[0]["status"],"FAIL")
    def test_missing_hold(self): self.assertEqual(check([self.row(None)])[0]["status"],"HOLD")
    def test_unverified_hold(self):
        r=self.row();r["measurement_verified"]=False
        self.assertEqual(check([r])[0]["status"],"HOLD")
    def test_unconfirmed_criterion(self):
        r=self.row();r["criterion_applicable"]=False
        self.assertEqual(check([r])[0]["status"],"HOLD")
    def test_not_applicable(self):
        self.assertEqual(check([self.row(not_applicable=True,reason="no island")])[0]["status"],"N/A")
    def test_bad_value(self):
        with self.assertRaises(ValueError): check([self.row(-1)])
    def test_duplicate(self):
        with self.assertRaises(ValueError): check([self.row(),self.row()])
    def test_bool(self):
        with self.assertRaises(ValueError): check([self.row(True)])
    def test_missing_basis(self):
        r=self.row();r["basis"]=""
        self.assertEqual(check([r])[0]["status"],"HOLD")
if __name__=="__main__":unittest.main()
