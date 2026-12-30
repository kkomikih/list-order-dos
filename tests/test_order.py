import json
import re
import sys
import tempfile
import unittest
from importlib.metadata import version
from pathlib import Path
from uuid import UUID

import yaml
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "list-order-dos"
sys.path.insert(0, str(SKILL / "scripts"))
import order


class Checks(unittest.TestCase):
    def setUp(self):
        self.d = json.loads((ROOT / "examples/demo.json").read_text())
        self.items = self.d["items"]
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dest = Path(tmp.name) / "out"

    def test_structure(self):
        ci = yaml.safe_load((ROOT / ".github/workflows/check.yml").read_text())
        self.assertEqual(ci["on"], ["push", "pull_request"])
        source = (SKILL / "SKILL.md").read_text()
        meta = yaml.safe_load(source.split("---", 2)[1])
        self.assertEqual(meta["name"], SKILL.name)
        self.assertIn("foto", meta["description"])
        self.assertIn("faktur", meta["description"])
        self.assertLess(len(source.splitlines()), 500)
        for header in [order.MAIN, order.EARLY]:
            self.assertIn(" | ".join(header), source)
        for f in ROOT.rglob("*.md"):
            if ".venv" in f.parts:
                continue
            for link in re.findall(r'\]\(([^)]+)\)', f.read_text()):
                if not link.startswith("https://"):
                    self.assertTrue((f.parent / link).is_file(), link)
        ui = yaml.safe_load((SKILL / "agents/openai.yaml").read_text())
        self.assertIn("$"+SKILL.name, ui["interface"]["default_prompt"])
        for p in (ROOT / "requirements.txt").read_text().splitlines():
            name, v = p.split("==")
            self.assertEqual(version(name), v)

    def test_roundtrip(self):
        file = order.build(self.d, self.dest)
        self.assertEqual(file.name, "ListOrder_DOS_2031-05-03.xlsx")
        w = load_workbook(file)
        self.assertEqual(w.sheetnames, ["ListOrder", "Dikirim Duluan"])
        a,b = w.worksheets
        self.assertEqual(a.max_row, 7)
        self.assertEqual(a["B2"].data_type, "s")
        self.assertEqual(a["C2"].value, "List Order 03-05-2031")
        self.assertEqual(a["D2"].value, "BELUM")
        self.assertEqual(a["J2"].value, "Belum")
        self.assertEqual(a["G3"].value, 48)
        self.assertEqual(a["G4"].value, 66)
        for k in ("K3","K4"):
            self.assertEqual(a[k].value, "8 bj mentah dikirim duluan")
        self.assertEqual(a["H6"].value, "bks")
        self.assertIsNone(a["G7"].value)
        self.assertTrue(a["G7"].fill.fgColor.rgb.endswith("FFF2CC"))
        self.assertEqual(list(b.values)[1:], [("Wortel",2,"kg"),("Udang",1,"kg")])
        self.assertEqual(len(set(c.value for c in a["A"][1:])), 1)
        w.close()

    def test_revision(self):
        first = order.matrices(self.d)[0][1][0]
        self.assertEqual(UUID(first).version, 4)
        self.assertNotEqual(first, order.matrices(dict(self.d,previous_id=first))[0][1][0])
        self.d["revision_id"] = first
        self.assertEqual(first, order.matrices(self.d)[0][1][0])
        self.assertRaises(ValueError, order.matrices, dict(self.d,previous_id=first))

    def test_special_only(self):
        self.d["items"] = self.items[1:3]
        self.assertEqual(order.matrices(self.d)[1], [order.EARLY])

    def test_reject(self):
        for key, bad in {"qty":[0,-1,True,1.5,"2",None,float("nan")],
                         "early":[0,3,None],"unit":[""],"category":["Other"]}.items():
            for value in bad:
                with self.subTest(key=key,value=value):
                    self.assertRaises(ValueError, order.matrices,
                                      dict(self.d,items=[dict(self.items[0], **{key:value})]))
        self.assertRaises(ValueError, order.matrices, dict(self.d,date="2031-02-29"))
        self.assertRaises(ValueError, order.matrices, dict(self.d,items=self.items*2))
        self.assertRaises(ValueError, order.unique, [("qty",1),("qty",2)])

    def test_literal(self):
        self.items[0].update(name="=1+1", qty=2.5)
        self.items[-1].update(unit="", note="Perlu dicek: unit dan jumlah")
        w = load_workbook(order.build(self.d, self.dest))
        self.assertEqual(w.active["F2"].data_type,"s")
        self.assertEqual(w.active["G2"].value,2.5)
        self.assertIsNone(w.active["H7"].value)
        w.close()

    def test_no_overwrite_and_tamper(self):
        f = order.build(self.d, self.dest)
        self.assertRaises(FileExistsError, order.build, self.d, self.dest)
        w = load_workbook(f)
        self.d["revision_id"] = w.active["A2"].value
        w.active["G2"] = "2"
        w.save(f)
        w.close()
        self.assertRaises(ValueError, order.verify, f, order.matrices(self.d))
