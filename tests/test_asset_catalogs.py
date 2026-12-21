import json
import unittest
from pathlib import Path
import ezdxf
from ezdxf import bbox

ROOT=Path(__file__).resolve().parents[1]

class LibraryTests(unittest.TestCase):
    def check(self,skill,name):
        a=ROOT/"skills"/skill/"assets"
        catalog=json.loads((a/"catalog.json").read_text(encoding="utf-8"))
        doc=ezdxf.readfile(a/name)
        self.assertEqual(doc.units,4)
        self.assertEqual(catalog["license"],"MIT")
        self.assertFalse(doc.audit().errors)
        rows=catalog["assets"]
        self.assertEqual(len(rows),len({x["id"] for x in rows}))
        self.assertEqual(len(doc.modelspace().query("INSERT")),len(rows))
        for row in rows:
            for view in row["views"]:
                with self.subTest(asset=row["id"],view=view):
                    b=doc.blocks[row["id"]+"_"+view]
                    self.assertEqual(b.block_record.dxf.units,4)
                    e=bbox.extents(b)
                    self.assertTrue(e.has_data)
                    want=(row["width_mm"],row["depth_mm"]) if view=="P" else ((row["width_mm"] if view=="F" else row["depth_mm"]), row["height_mm"])
                    self.assertAlmostEqual(e.size.x,want[0],delta=.1)
                    self.assertAlmostEqual(e.size.y,want[1],delta=.1)
                    self.assertTrue(all(x.dxf.layer=="0" for x in b))
    def test_furnishings(self):self.check("cad-furnishing-library","furnishing-library.dxf")
    def test_landscape(self):self.check("landscape-design-library","landscape-library.dxf")

if __name__=="__main__":unittest.main()
