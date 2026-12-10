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
        count = validate.check_section(
            0, make_section(["header sticky", "nav"], have=["nav"], missing=["header sticky"]), report
        )
        self.assertEqual(count, 2)
        self.assertEqual(report.errors, [])
        self.assertEqual(report.warnings, [])

    def test_duplikat_dilaporkan_sekali(self):
        report = validate.Report()
        validate.check_section(
            0, make_section(["nav", "nav", "nav"], missing=["nav"]), report
        )
        duplicate_errors = [e for e in report.errors if "duplikat" in e]
        self.assertEqual(len(duplicate_errors), 1)

    def test_kunci_hilang_error(self):
        report = validate.Report()
        validate.check_section(0, {"id": "01-x", "title": "X", "items": ["a"]}, report)
        self.assertTrue(any("tidak ada" in e for e in report.errors))

    def test_status_tidak_persis_jadi_error(self):
        report = validate.Report()
        validate.check_section(
            0, make_section(["nav", "search"], have=["** nav"], missing=["search"]), report
        )
        self.assertTrue(any("bukan nama item persis" in e for e in report.errors))

    def test_status_harus_membagi_semua_item(self):
        report = validate.Report()
        validate.check_section(
            0, make_section(["nav", "search"], have=["nav"]), report
        )
        self.assertTrue(any("belum terklasifikasi" in e for e in report.errors))

    def test_order_hanya_item_missing(self):
        report = validate.Report()
        validate.check_section(
            0,
            make_section(["nav", "search"], have=["nav"], missing=["search"], order=["nav"]),
            report,
        )
        self.assertTrue(any("order hanya boleh" in e for e in report.errors))


class TestDataAsli(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "data" / "checklist.json").read_text(encoding="utf-8"))

    def test_enam_bagian(self):
        self.assertEqual(len(self.data["sections"]), 6)

    def test_total_item_594(self):
        total = sum(len(section["items"]) for section in self.data["sections"])
        self.assertEqual(total, 594)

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
        self.assertIn("| **Total** | **594** |", text)

    def test_llms_txt_ada_dan_menunjuk_file_lengkap(self):
        index = (ROOT / "llms.txt").read_text(encoding="utf-8")
        self.assertIn("llms-full.txt", index)
        self.assertIn("AGENTS.md", index)

    def test_llms_full_versi_inggris(self):
        text = (ROOT / "llms-full.txt").read_text(encoding="utf-8")
        self.assertIn("Usage rules", text)
        self.assertIn("594", text)


if __name__ == "__main__":
    unittest.main()


class TestAudit(unittest.TestCase):
    def _section(self):
        return {"id": "03-onboarding", "title": "Onboarding",
                "items": [f"item {i}" for i in range(1, 16)],
                "have": ["item 1"], "missing": [f"item {i}" for i in range(2, 16)],
                "order": ["item 5", "item 3"]}

    def test_reset_empties_status(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import audit
        section = self._section()
        audit.reset_section(section)
        self.assertEqual(section["have"], [])
        self.assertEqual(len(section["missing"]), 15)
        self.assertEqual(section["order"], section["items"][:10])

    def test_apply_answers_keeps_ranked_order(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import audit
        section = self._section()
        audit.apply_answers(section, ["item 5", "item 2"])
        self.assertEqual(section["have"], ["item 2", "item 5"])
        self.assertEqual(section["order"][0], "item 3")
        self.assertEqual(len(section["order"]), 10)
        self.assertTrue(set(section["order"]) <= set(section["missing"]))
