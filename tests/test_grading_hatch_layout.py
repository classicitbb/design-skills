import sys,tempfile,unittest
from pathlib import Path
import ezdxf
ROOT=Path(__file__).resolve().parents[1]
for name in ("cad-site-grading","cad-hatching","cad-layout-driving"):
    sys.path.insert(0,str(ROOT/"skills"/name/"scripts"))
import grading_checks as grade
import hatch_audit as hatch
import layout_audit as layout
import build_demo
class GradeTest(unittest.TestCase):
    def test_slope(self):self.assertEqual(grade.slope((0,0,100),(1000,0,90))["signed_grade_percent"],-1)
    def test_zero(self):
        with self.assertRaises(ValueError):grade.slope((0,0,100),(0,0,90))
    def test_volume_fill(self):
        r=grade.triangle([(0,0),(1000,0),(0,1000)],[0]*3,[100]*3)
        self.assertAlmostEqual(r["fill_m3"],.05);self.assertEqual(r["cut_m3"],0)
    def test_mixed_sign(self):
        r=grade.triangle([(0,0),(1000,0),(0,1000)],[100]*3,[200,0,200])
        self.assertAlmostEqual(r["cut_m3"],1/240);self.assertAlmostEqual(r["fill_m3"],5/240);self.assertAlmostEqual(r["net_fill_m3"],1/60)
    def test_degenerate(self):
        with self.assertRaises(ValueError):grade.triangle([(0,0),(1000,0),(2000,0)],[0]*3,[100]*3)
class BoundaryTest(unittest.TestCase):
    def test_rectangle(self):self.assertIsNone(hatch.polygon([(0,0),(10,0),(10,5),(0,5)]))
    def test_bowtie(self):self.assertEqual(hatch.polygon([(0,0),(10,5),(10,0),(0,5)]),"self-intersection")
    def test_duplicate(self):self.assertIsNotNone(hatch.polygon([(0,0),(10,5),(10,5),(0,5)]))
class LayoutTest(unittest.TestCase):
    def test_mm(self):self.assertEqual(layout.denominator(200,20000,1,1),100)
    def test_cm_mm(self):self.assertEqual(layout.denominator(200,2000,10,1),100)
    def test_cm_cm(self):self.assertEqual(layout.denominator(20,2000,10,10),100)
    def test_demo(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"sample.dxf";build_demo.build(p);doc=ezdxf.readfile(p)
            self.assertFalse(doc.audit().errors);self.assertEqual(doc.units,4)
            hs=hatch.inspect_doc(doc);self.assertEqual(len(hs),1);self.assertTrue(hs[0]["associative_flag"]);self.assertEqual(hs[0]["hatch_style"],0);self.assertEqual(hs[0]["paths"][1]["flags"]&16,16);self.assertEqual(len(hs[0]["paths"]),2);self.assertTrue(all(len(x["source_handles"])==1 for x in hs[0]["paths"]));self.assertEqual(hs[0]["warnings"],["multiple loops: verify containment, islands and plot"])
            ls=layout.inspect_doc(doc,1,1);self.assertEqual(len(ls),2)
            for row in ls:
                self.assertEqual(row["paper_plot_scale"],[1.0,1.0]);self.assertEqual(row["paper_width"],420);self.assertEqual(row["paper_height"],297)
                v=row["viewports"][0];self.assertTrue(v["locked"]);self.assertEqual(v["scale_denominator"],100);self.assertEqual(len(v["warnings"]),0);self.assertIsNotNone(v["simple_model_xy_bounds"])
            self.assertNotEqual(ls[0]["viewports"][0]["frozen_layers"],ls[1]["viewports"][0]["frozen_layers"])
            with self.assertRaises(FileExistsError):build_demo.build(p)
if __name__=="__main__":unittest.main()
