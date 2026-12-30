import csv
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "list-order-dos" / "scripts"))
from cari_item import candidates, SOURCE


class ReferenceTests(unittest.TestCase):
    def test_public_columns_and_coverage(self):
        with SOURCE.open(encoding="utf-8") as stream:
            reader = csv.reader(stream)
            self.assertEqual(next(reader), ["Kategori", "NamaItem", "Satuan"])
            rows = list(reader)
        self.assertEqual(len(rows), 189)
        self.assertEqual(len(set(tuple(row) for row in rows)), 189)
        self.assertEqual(len(set(row[1] for row in rows)), 181)
        for category, name, unit in rows:
            for field in (category, name, unit):
                self.assertTrue(field[0].isalpha() and field.isprintable())
            first, options = candidates(name)[0]
            self.assertEqual(name, first)
            self.assertIn((category, unit), options)

    def test_fuzzy(self):
        self.assertEqual([n for n, _ in candidates("KRUPUK udng")][:2],
                         ["Krupuk Udang", "Krupuk Udang Besar"])
        self.assertEqual(candidates("masako aym")[0][0], "Masako Ayam")

    def test_options(self):
        self.assertEqual(candidates("kresek jumbo"),
                         [("Kresek Jumbo", [("Non-food", "ikt"), ("Non-food", "kg")])])
        self.assertEqual(len(candidates("You C1000")[0][1]), 3)
        self.assertEqual(candidates("air mineral 1.5 l")[0][0], "Air Mineral 1,5 L")

    def test_unknown(self):
        self.assertEqual(candidates("zzzzzzzz"), [])
        self.assertRaises(ValueError, candidates, "??")
