"""Test untuk scripts/validate.py dan scripts/build_context.py.

Python standard library saja:
    python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(filename: str):
    path = ROOT / "scripts" / filename
    spec = importlib.util.spec_from_file_location(filename.removesuffix(".py"), path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


validate = load("validate.py")
build_context = load("build_context.py")


def make_section(items, have=(), missing=(), order=()):
    return {
        "id": "01-shell-global",
        "title": "Shell global",
        "items": list(items),
        "have": list(have),
        "missing": list(missing),
        "order": list(order),
    }


class TestCheckSection(unittest.TestCase):
    def test_bersih_tanpa_masalah(self):
        report = validate.Report()
        count = validate.check_section(0, make_section(["header sticky", "nav"]), report)
        self.assertEqual(count, 2)
        self.assertEqual(report.errors, [])
        self.assertEqual(report.warnings, [])

    def test_duplikat_dilaporkan_sekali(self):
        report = validate.Report()
        validate.check_section(0, make_section(["nav", "nav", "nav"]), report)
        self.assertEqual(len(report.errors), 1)
        self.assertIn("duplikat", report.errors[0])

    def test_kunci_hilang_error(self):
        report = validate.Report()
        validate.check_section(0, {"id": "01-x", "title": "X", "items": ["a"]}, report)
        self.assertTrue(any("tidak ada" in e for e in report.errors))

    def test_penanda_tertinggal_jadi_peringatan(self):
        report = validate.Report()
        validate.check_section(0, make_section(["nav", "search"], have=["** nav"]), report)
        self.assertEqual(report.errors, [])
        self.assertTrue(any("berawalan" in w for w in report.warnings))


class TestDataAsli(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "data" / "checklist.json").read_text(encoding="utf-8"))

    def test_enam_bagian(self):
        self.assertEqual(len(self.data["sections"]), 6)

    def test_total_item_1006(self):
        total = sum(len(section["items"]) for section in self.data["sections"])
        self.assertEqual(total, 1006)

    def test_validator_lulus(self):
        self.assertEqual(validate.main(), 0)

    def test_markdown_per_bagian_ada(self):
        for section in self.data["sections"]:
            path = ROOT / "checklist" / f"{section['id']}.md"
            self.assertTrue(path.is_file(), f"hilang: {path}")


class TestBuildContext(unittest.TestCase):
    def test_file_konteks_mutakhir(self):
        self.assertEqual(build_context.main(["--check"]), 0)

    def test_isi_konteks_memuat_semua_bagian(self):
        text = build_context.render("id")
        data = json.loads((ROOT / "data" / "checklist.json").read_text(encoding="utf-8"))
        for section in data["sections"]:
            self.assertIn(section["id"], text)
        self.assertIn("| **Total** | **1006** |", text)

    def test_llms_txt_ada_dan_menunjuk_file_lengkap(self):
        index = (ROOT / "llms.txt").read_text(encoding="utf-8")
        self.assertIn("llms-full.txt", index)
        self.assertIn("AGENTS.md", index)

    def test_llms_full_versi_inggris(self):
        text = (ROOT / "llms-full.txt").read_text(encoding="utf-8")
        self.assertIn("Usage rules", text)
        self.assertIn("1006", text)


if __name__ == "__main__":
    unittest.main()
