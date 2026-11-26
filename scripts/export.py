#!/usr/bin/env python3
"""Ekspor data/checklist.json ke format lain.

Pakai:
    python3 scripts/export.py                     # ringkasan Markdown ke stdout
    python3 scripts/export.py --format csv        # semua item, satu baris per item
    python3 scripts/export.py --format json       # JSON ringkas per bagian
    python3 scripts/export.py --section 03 --format csv
    python3 scripts/export.py --format csv --out build/checklist.csv
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "checklist.json"


def load(section_filter: str | None) -> dict:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    if section_filter:
        prefix = section_filter.zfill(2)
        data["sections"] = [s for s in data["sections"] if s["id"].startswith(prefix)]
        if not data["sections"]:
            raise SystemExit(f"bagian {prefix} tidak ditemukan")
    return data


def status_map(section: dict) -> dict[str, str]:
    have = {item.strip().lower() for item in section["have"]}
    missing = {item.strip().lower() for item in section["missing"]}
    out = {}
    for item in section["items"]:
        key = item.strip().lower()
        out[item] = "punya" if key in have else "belum" if key in missing else "tidak-diketahui"
    return out


def as_csv(data: dict) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(["bagian", "judul", "item", "status"])
    for section in data["sections"]:
        for item, status in status_map(section).items():
            writer.writerow([section["id"], section["title"], item, status])
    return buffer.getvalue()


def as_json(data: dict) -> str:
    payload = {
        "name": data.get("name"),
        "version": data.get("version"),
        "sections": [
            {
                "id": section["id"],
                "title": section["title"],
                "total": len(section["items"]),
                "have": len(section["have"]),
                "missing": len(section["missing"]),
                "items": [
                    {"item": item, "status": status}
                    for item, status in status_map(section).items()
                ],
            }
            for section in data["sections"]
        ],
    }
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def as_markdown(data: dict) -> str:
    lines = [
        f"# {data.get('full_name', 'Integra')} — {data.get('version')}",
        "",
        "| Bagian | Item | Punya | Belum | Tidak diketahui |",
        "|---|--:|--:|--:|--:|",
    ]
    for section in data["sections"]:
        statuses = list(status_map(section).values())
        lines.append(
            f"| {section['id']} | {len(section['items'])} | "
            f"{statuses.count('punya')} | {statuses.count('belum')} | "
            f"{statuses.count('tidak-diketahui')} |"
        )
    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Ekspor checklist Integra.")
    parser.add_argument("--format", choices=("md", "csv", "json"), default="md")
    parser.add_argument("--section", help="nomor bagian, mis. 03")
    parser.add_argument("--out", help="path file keluaran; default stdout")
    args = parser.parse_args(argv)

    data = load(args.section)
    text = {"md": as_markdown, "csv": as_csv, "json": as_json}[args.format](data)

    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
        print(f"ditulis: {out} ({len(text)} karakter)")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
