#!/usr/bin/env python3
"""Regenerasi context/integra-context.md dari data/checklist.json.

Satu file gabungan untuk ditempel atau di-fetch AI agent. Deterministik:
jalankan ulang, hasilnya sama selama data tidak berubah.

Pakai: python3 scripts/build_context.py [--check]
       --check   keluar dengan kode 1 kalau file di disk sudah tidak sama
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "checklist.json"
OUT = ROOT / "context" / "integra-context.md"
REPO = "https://github.com/adiprmx/integra"

HEADER = """# Integra — konteks proyek

File ini dihasilkan otomatis oleh `scripts/build_context.py` dari `data/checklist.json`.
Jangan diedit manual. Repo: {repo}

## Apa ini

Konteks proyek dan checklist kelengkapan untuk membangun website dan aplikasi.
Dibuat supaya AI agent dan manusia memakai pemahaman yang sama tentang apa yang
dibangun, untuk siapa, dan apa yang masih kurang.

## Aturan pemakaian

1. Kerjakan hanya bagian yang relevan dengan tugas. Jangan mulai dari semua item.
2. Jangan menambah item di luar daftar ini tanpa bertanya. Kalau butuh, tulis sebagai usulan.
3. Status `Punya` hanya untuk item yang terbukti ada dan berfungsi. Ragu = `Belum`.
4. Satu item, satu status. Item `Punya` tidak masuk urutan.
5. Selalu sebut nomor bagian (01–06) saat merujuk item.
6. Skor dihitung per bagian: jumlah `Punya` dibagi jumlah item bagian itu.
   Jangan menggabungkan skor semua bagian menjadi satu angka.

## Ringkasan

{summary}

## Isi

"""

FOOTER = """
## Format laporan audit

```text
Bagian: <nomor> <nama bagian>
Punya: <jumlah>
Belum: <jumlah>
Urutan:
1. <nama item>
2. <nama item>
```

## Berkas terkait

- `AGENTS.md` — aturan kerja agent
- `data/checklist.json` — data mentah
- `checklist/*.md` — versi manusia per bagian
- `docs/prompt-templates.md` — prompt siap tempel
"""


def build() -> str:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    sections = data["sections"]

    total_items = sum(len(s["items"]) for s in sections)
    total_have = sum(len(s["have"]) for s in sections)
    total_missing = sum(len(s["missing"]) for s in sections)

    summary = [
        f"Total: **{total_items} item** — {total_have} Punya, {total_missing} Belum.",
        "",
        "| Bagian | Item | Punya | Belum |",
        "|---|--:|--:|--:|",
    ]
    for section in sections:
        summary.append(
            f"| {section['id']} | {len(section['items'])} | "
            f"{len(section['have'])} | {len(section['missing'])} |"
        )
    summary.append(f"| **Total** | **{total_items}** | **{total_have}** | **{total_missing}** |")

    parts = [HEADER.format(repo=REPO, summary="\n".join(summary))]

    for section in sections:
        parts.append(f"## {section['id']}\n\n{section['title']}\n")
        parts.append(
            f"Item: {len(section['items'])} — Punya {len(section['have'])}, "
            f"Belum {len(section['missing'])}.\n"
        )
        parts.append("### Item\n")
        parts.append("\n".join(f"- {item}" for item in section["items"]))
        parts.append("")

        if section.get("order"):
            parts.append("### Urutan pengerjaan\n")
            parts.append("\n".join(f"{i}. {step}" for i, step in enumerate(section["order"], 1)))
            parts.append("")

    parts.append(FOOTER)
    text = "\n".join(parts)
    return text if text.endswith("\n") else text + "\n"


def main(argv: list[str]) -> int:
    text = build()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    old = OUT.read_text(encoding="utf-8") if OUT.is_file() else ""

    if "--check" in argv:
        if old != text:
            print(f"KEDALUWARSA: {OUT.relative_to(ROOT)} berbeda dari data/checklist.json")
            print("Jalankan: python3 scripts/build_context.py")
            return 1
        print(f"OK: {OUT.relative_to(ROOT)} mutakhir ({len(text)} karakter)")
        return 0

    OUT.write_text(text, encoding="utf-8")
    print(f"ditulis: {OUT.relative_to(ROOT)} ({len(text)} karakter)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
