#!/usr/bin/env python3
"""Validasi konsistensi data/checklist.json, checklist/*.md, dan tabel di README.

Tanpa dependency eksternal. Dipakai lokal dan di CI.

Exit 0 = lulus (peringatan boleh ada). Exit 1 = ada error.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "checklist.json"
README = ROOT / "README.md"
CHECKLIST = ROOT / "checklist"

SECTION_KEYS = ("id", "title", "items", "have", "missing", "order")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def print(self) -> None:
        for msg in self.errors:
            print(f"ERROR  {msg}")
        for msg in self.warnings:
            print(f"WARN   {msg}")
        print()
        print(f"{len(self.errors)} error, {len(self.warnings)} peringatan")


def load_sections(report: Report) -> list[dict]:
    if not DATA.is_file():
        report.error("data/checklist.json tidak ditemukan")
        return []

    try:
        data = json.loads(DATA.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        report.error(f"data/checklist.json bukan JSON valid: {exc}")
        return []

    for key in ("name", "version", "sections"):
        if key not in data:
            report.error(f"kunci wajib '{key}' tidak ada di data/checklist.json")

    if not re.fullmatch(r"\d+\.\d+\.\d+", str(data.get("version", ""))):
        report.error(
            f"version {data.get('version')!r} bukan semver (x.y.z). "
            "Menghapus atau mengganti nama item berarti naik major."
        )

    sections = data.get("sections")
    if not isinstance(sections, list):
        report.error("'sections' harus berupa list")
        return []

    if len(sections) != 6:
        report.error(f"jumlah bagian harus 6, ditemukan {len(sections)}")

    return sections


def check_section(index: int, section: dict, report: Report) -> int:
    label = section.get("id", f"bagian #{index + 1}")

    for key in SECTION_KEYS:
        if key not in section:
            report.error(f"{label}: kunci '{key}' tidak ada")

    items = section.get("items")
    if not isinstance(items, list):
        report.error(f"{label}: 'items' harus berupa list")
        return 0

    for key in ("have", "missing", "order"):
        value = section.get(key)
        if not isinstance(value, list):
            report.error(f"{label}: '{key}' harus berupa list")

    for key in ("items", "have", "missing", "order"):
        for entry in section.get(key, []) or []:
            if not isinstance(entry, str) or not entry.strip():
                report.error(f"{label}: entri kosong atau bukan string di '{key}'")

    normalised = [item.strip().lower() for item in items]
    seen: set[str] = set()
    reported: set[str] = set()
    for item in normalised:
        if item in seen and item not in reported:
            report.error(f"{label}: item duplikat dalam satu bagian: {item!r}")
            reported.add(item)
        seen.add(item)

    item_set = set(items)
    for field in ("have", "missing", "order"):
        entries = section.get(field, []) or []
        if len(entries) != len(set(entries)):
            report.error(f"{label}: entri duplikat di '{field}'")
        for entry in entries:
            if entry not in item_set:
                report.error(
                    f"{label}: entri di '{field}' bukan nama item persis: {entry[:60]!r}"
                )

    have = set(section.get("have", []) or [])
    missing = set(section.get("missing", []) or [])
    order = set(section.get("order", []) or [])
    if have & missing:
        report.error(f"{label}: item berstatus ganda di have dan missing: {sorted(have & missing)}")
    if have | missing != item_set:
        unclassified = sorted(item_set - have - missing)
        report.error(
            f"{label}: have + missing harus sama persis dengan items; "
            f"belum terklasifikasi: {unclassified}"
        )
    if not order <= missing:
        report.error(
            f"{label}: order hanya boleh berisi item missing; "
            f"pelanggar: {sorted(order - missing)}"
        )

    return len(items)


def check_global(sections: list[dict], report: Report) -> None:
    """Satu kemampuan, satu rumah: item tidak boleh muncul di dua bagian."""
    seen: dict[str, str] = {}
    for section in sections:
        sid = str(section.get("id", ""))
        for item in section.get("items", []) or []:
            key = item.strip().lower()
            if key in seen and seen[key] != sid:
                report.error(
                    f"item muncul di dua bagian ({seen[key]} dan {sid}): {item!r}"
                )
            seen.setdefault(key, sid)


def readme_counts(report: Report) -> dict[str, list[int]]:
    """Ambil angka per bagian dan total dari tabel README."""
    if not README.is_file():
        report.error("README.md tidak ditemukan")
        return {}

    found: dict[str, list[int]] = {}
    row = re.compile(r"^\|\s*(\d{2})\s*\|[^|]*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|")
    for line in README.read_text(encoding="utf-8").splitlines():
        match = row.match(line)
        if match:
            found[match.group(1)] = [int(match.group(i)) for i in (2, 3, 4)]

    total = re.search(
        r"\*\*Total\*\*\s*\|\s*\*\*(\d+)\*\*\s*\|\s*\*\*(\d+)\*\*\s*\|\s*\*\*(\d+)\*\*",
        README.read_text(encoding="utf-8"),
    )
    if total:
        found["total"] = [int(total.group(i)) for i in (1, 2, 3)]
    else:
        report.error("baris Total tidak ditemukan atau formatnya berubah di README.md")

    return found


def check_counts(sections: list[dict], readme: dict[str, list[int]], report: Report) -> None:
    totals = [0, 0, 0]
    for index, section in enumerate(sections):
        sid = str(section.get("id", ""))
        actual = [
            len(section.get("items") or []),
            len(section.get("have") or []),
            len(section.get("missing") or []),
        ]
        totals = [a + b for a, b in zip(totals, actual)]

        expected = readme.get(sid[:2]) if sid[:2].isdigit() else None
        if expected is None:
            report.error(f"{sid or index}: angka untuk bagian ini tidak ada di tabel README")
        elif expected != actual:
            report.error(
                f"{sid}: tabel README {expected} tidak sama dengan data {actual} "
                "(item, punya, belum)"
            )

    if "total" in readme and readme["total"] != totals:
        report.error(f"baris Total README {readme['total']} tidak sama dengan data {totals}")


def check_markdown(sections: list[dict], report: Report) -> None:
    for section in sections:
        sid = str(section.get("id", ""))
        path = CHECKLIST / f"{sid}.md"
        if not path.is_file():
            report.error(f"file checklist hilang: checklist/{sid}.md")
            continue
        text = path.read_text(encoding="utf-8")
        if section.get("title") and section["title"].split(" / ")[0].lower() not in text.lower():
            report.warn(f"checklist/{sid}.md: judul bagian tidak muncul di isi file")
        have = set(section.get("have", []) or [])
        for item in section.get("items", []) or []:
            mark = "x" if item in have else " "
            if f"- [{mark}] {item}" not in text:
                report.error(
                    f"checklist/{sid}.md: baris centang tidak cocok untuk item {item!r} "
                    "(jalankan scripts/build_context.py)"
                )


def check_links(report: Report) -> None:
    """Semua tautan relatif di seluruh dokumen harus menunjuk file yang ada."""
    import re

    pattern = re.compile(r"\]\(([^)\s]+)\)")
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts or "node_modules" in path.parts:
            continue
        for target in pattern.findall(path.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = target.split("#")[0]
            if not clean:
                continue
            if not (path.parent / clean).exists():
                rel = path.relative_to(ROOT)
                report.error(f"tautan mati: {rel} menunjuk {clean}")


def check_bilingual(report: Report) -> None:
    """Setiap dokumen wajib punya pasangan Inggris dan Indonesia."""
    if not (ROOT / "README.md").is_file() or not (ROOT / "README-ID.md").is_file():
        report.error("README dua bahasa tidak lengkap: README.md dan README-ID.md harus ada")

    root_pairs = (
        "AGENTS",
        "CONTRIBUTING",
        "CODE_OF_CONDUCT",
        "SECURITY",
        "SUPPORT",
        "ROADMAP",
        "CHANGELOG",
    )
    for name in root_pairs:
        if not (ROOT / f"{name}.md").is_file():
            report.error(f"dokumen hilang: {name}.md")
        if not (ROOT / "i18n" / "id" / f"{name}.md").is_file():
            report.error(f"pasangan bahasa hilang: i18n/id/{name}.md")

    for name in ("how-to-use", "glossary", "ai-instructions", "prompt-templates"):
        if not (ROOT / "docs" / f"{name}.md").is_file():
            report.error(f"dokumen hilang: docs/{name}.md")
        if not (ROOT / "i18n" / "id" / "docs" / f"{name}.md").is_file():
            report.error(f"pasangan bahasa hilang: i18n/id/docs/{name}.md")


AGENT_ENTRYPOINTS = (
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    ".cursorrules",
    ".windsurfrules",
    ".aider.conf.yml",
    ".github/copilot-instructions.md",
)


def check_agent_entrypoints(report: Report) -> None:
    """Setiap tool AI butuh pintu masuk yang menunjuk aturan kerja yang sama."""
    for relative in AGENT_ENTRYPOINTS:
        path = ROOT / relative
        if not path.is_file():
            report.error(f"pintu masuk agent hilang: {relative}")
            continue
        text = path.read_text(encoding="utf-8")
        if "AGENTS.md" not in text:
            report.error(f"{relative} tidak merujuk AGENTS.md")

    for generated in ("llms.txt", "llms-full.txt", "context/integra-context.md"):
        if not (ROOT / generated).is_file():
            report.error(f"file konteks hilang: {generated} (jalankan scripts/build_context.py)")


def main() -> int:
    report = Report()
    sections = load_sections(report)
    if sections:
        for index, section in enumerate(sections):
            check_section(index, section, report)
        check_global(sections, report)
        check_counts(sections, readme_counts(report), report)
        check_markdown(sections, report)
    check_links(report)
    check_bilingual(report)
    check_agent_entrypoints(report)
    report.print()
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
