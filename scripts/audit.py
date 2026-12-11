#!/usr/bin/env python3
"""Pakai Integra untuk produkmu sendiri.

Pakai:
    python3 scripts/audit.py --reset          # kosongkan status: mulai dari nol
    python3 scripts/audit.py --section 03     # audit interaktif satu bagian
    python3 scripts/audit.py                  # pilih bagian dari menu

Audit menanyakan tiap item satu-satu: y = terbukti ada di produk,
n = tidak ada / rusak / ragu (ragu berarti Missing). Enter = n.
Hasilnya ditulis ke data/checklist.json lalu file hasil generate
diperbarui otomatis. Order diisi 10 Missing pertama menurut urutan
prioritas lama yang masih Missing, lalu sisa item menurut urutan daftar;
susun ulang Order sesudahnya sesuai dampak ke pengguna.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "checklist.json"
ORDER_SIZE = 10


def load() -> dict:
    return json.loads(DATA.read_text(encoding="utf-8"))


def save(data: dict) -> None:
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _bar(pct: float) -> str:
    filled = round(pct / 10)
    return "`" + "█" * filled + "░" * (10 - filled) + "`"


def update_readmes(data: dict) -> None:
    """Samakan tabel angka README.md dan README-ID.md dengan data."""
    for name, comma in (("README.md", False), ("README-ID.md", True)):
        path = ROOT / name
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        for section in data["sections"]:
            items, have = len(section["items"]), len(section["have"])
            pct = have / items * 100 if items else 0
            shown = f"{pct:.1f}".replace(".", ",") if comma else f"{pct:.1f}"
            pattern = re.compile(
                r"(\|\s*" + section["id"][:2] + r"\s*\|[^|]*\|)\s*\d+\s*\|\s*\d+\s*\|\s*\d+\s*\|[^|]*\|")
            text = pattern.sub(
                lambda m: f"{m.group(1)} {items} | {have} | {items - have} | {_bar(pct)} {shown}% |",
                text, count=1)
        items = sum(len(s["items"]) for s in data["sections"])
        have = sum(len(s["have"]) for s in data["sections"])
        pct = have / items * 100 if items else 0
        shown = f"{pct:.1f}".replace(".", ",") if comma else f"{pct:.1f}"
        text = re.sub(r"\|\s*\|\s*\*\*Total\*\*[^\n]*",
                      f"| | **Total** | **{items}** | **{have}** | **{items - have}** | **{shown}%** |",
                      text, count=1)
        path.write_text(text, encoding="utf-8")


def rebuild() -> None:
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build_context.py")],
                   check=True, cwd=ROOT)


def reset_section(section: dict) -> None:
    section["have"] = []
    section["missing"] = list(section["items"])
    section["order"] = list(section["items"][:ORDER_SIZE])


def apply_answers(section: dict, have: list[str]) -> None:
    """Tulis hasil audit satu bagian: have, missing, order 10 pertama."""
    have_set = set(have)
    section["have"] = [item for item in section["items"] if item in have_set]
    section["missing"] = [item for item in section["items"] if item not in have_set]
    missing_set = set(section["missing"])
    ranked = [item for item in section.get("order", []) if item in missing_set]
    ranked += [item for item in section["missing"] if item not in ranked]
    section["order"] = ranked[:ORDER_SIZE]


def pick_section(data: dict, wanted: str | None) -> dict:
    if wanted:
        prefix = wanted.zfill(2)
        for section in data["sections"]:
            if section["id"].startswith(prefix):
                return section
        raise SystemExit(f"bagian {prefix} tidak ditemukan (pilih 01-06)")
    for section in data["sections"]:
        print(f"  {section['id'][:2]}  {section['title']} "
              f"({len(section['have'])}/{len(section['items'])} Have)")
    choice = input("Pilih bagian (01-06): ").strip()
    return pick_section(data, choice)


def audit_section(section: dict) -> list[str]:
    print(f"\n{section['id']} — {section['title']} ({len(section['items'])} item)")
    print("y = terbukti ada dan berfungsi · n/Enter = Missing · q = berhenti\n")
    have: list[str] = []
    for index, item in enumerate(section["items"], 1):
        answer = input(f"[{index}/{len(section['items'])}] {item} [y/N] ").strip().lower()
        if answer == "q":
            raise SystemExit("audit dibatalkan, tidak ada yang ditulis")
        if answer in ("y", "ya", "yes"):
            have.append(item)
    return have


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit produkmu dengan Integra")
    parser.add_argument("--reset", action="store_true",
                        help="kosongkan semua status, mulai dari nol")
    parser.add_argument("--section", help="nomor bagian 01-06")
    parser.add_argument("--yes", action="store_true", help="tanpa konfirmasi reset")
    args = parser.parse_args()

    data = load()
    if args.reset:
        if not args.yes:
            answer = input("Kosongkan status 789 item? [y/N] ").strip().lower()
            if answer not in ("y", "ya", "yes"):
                print("dibatalkan")
                return 1
        for section in data["sections"]:
            reset_section(section)
        save(data)
        update_readmes(data)
        rebuild()
        print("Status dikosongkan: 0 Have, 789 Missing. "
              "Berikutnya: python3 scripts/audit.py --section 01")
        return 0

    section = pick_section(data, args.section)
    have = audit_section(section)
    apply_answers(section, have)
    save(data)
    update_readmes(data)
    rebuild()
    print(f"\n{section['title']}: {len(section['have'])} Have, "
          f"{len(section['missing'])} Missing")
    print("Order berikutnya:")
    for index, item in enumerate(section["order"], 1):
        print(f"  {index}. {item}")
    print("\nTabel README sudah diperbarui. Periksa: python3 scripts/validate.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
