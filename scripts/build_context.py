#!/usr/bin/env python3
"""Generate the agent-facing context files from data/checklist.json.

Outputs, all deterministic:
    checklist/<section>.md       human checklist, checkbox per item
    context/integra-context.md   full context, Indonesian (human + agent)
    llms-full.txt                full context, English labels
    llms.txt                     index and usage rules (llmstxt.org convention)

Usage:
    python3 scripts/build_context.py            write all files
    python3 scripts/build_context.py --check    exit 1 if any file is stale
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "checklist.json"
REPO = "https://github.com/adiprmx/integra"

OUTPUTS = {
    "md": ROOT / "context" / "integra-context.md",
    "full": ROOT / "llms-full.txt",
    "index": ROOT / "llms.txt",
}

RULES_ID = """## Aturan pemakaian

1. Kerjakan hanya bagian yang relevan dengan tugas. Jangan mulai dari semua item.
2. Jangan menambah item di luar daftar ini tanpa bertanya. Kalau butuh, tulis sebagai usulan.
3. Status `Punya` (Have) hanya untuk item yang terbukti ada dan berfungsi. Ragu berarti Belum.
4. Satu item, satu status. Item Punya tidak masuk urutan.
5. Selalu sebut nomor bagian (01-06) saat merujuk item.
6. Skor dihitung per bagian: jumlah Punya dibagi jumlah item bagian itu.
   Jangan menggabungkan skor semua bagian menjadi satu angka.
"""

RULES_EN = """## Usage rules

1. Work only on the section that matters for the task. Never start with all items.
2. Do not add items outside this list without asking. If you need one, mark it as a proposal.
3. Status `Have` only for items proven to exist and work. When unsure, treat it as Missing.
4. One status per item. Have items never appear in an order list.
5. Always cite the section number (01-06) when referencing an item.
6. Score a section as Have divided by its item count. Never sum section scores into one number.
"""

STACK_EN = """## Infrastructure — where every layer lives

Integra is two connected halves: this checklist (what must exist) and the
fullstack-needs research (where every layer lives: 160 infrastructure needs,
1,000 provider entries). Short map: docs/stack.md in this repo. Full hunt:
https://github.com/adiprmx/fullstack-needs

Before writing code, state the stack as a table, one row per layer the
product needs: frontend hosting/CDN, edge compute, backend runtime,
database, KV/cache, object storage, auth, realtime, queue/cron, email,
payments, search, AI/LLM, egress/IP/proxy, DNS, observability, analytics.
Each row: provider, quota ceiling, expected load, backup lane.
Rules: quota is measured before load is placed; every critical lane has a
backup lane from day one (combo/mix/rotate); never weld the engine to one
host; free-forever beats free-trial; diagnosis from the official error code.
"""

STACK_ID = """## Infrastruktur — tiap lapisan tinggal di mana

Integra adalah dua separuh yang tersambung: checklist ini (apa yang harus
ada) dan riset fullstack-needs (di mana tiap lapisan tinggal: 160 kebutuhan
infrastruktur, 1.000 entri provider). Peta ringkasnya: docs/stack.md di repo
ini. Perburuan lengkapnya: https://github.com/adiprmx/fullstack-needs

Sebelum menulis kode, sebutkan stack sebagai tabel, satu baris per lapisan
yang dibutuhkan produk: hosting frontend/CDN, edge compute, runtime backend,
database, KV/cache, object storage, auth, realtime, antrean/cron, email,
pembayaran, pencarian, AI/LLM, egress/IP/proxy, DNS, observability, analitik.
Tiap baris: provider, plafon kuota, beban yang diperkirakan, jalur cadangan.
Aturan: kuota diukur sebelum beban ditaruh; tiap jalur kritis punya jalur
cadangan sejak hari pertama (combo/mix/rotate); jangan las mesin ke satu
host; free-forever mengalahkan free-trial; diagnosis dari kode error resmi.
"""

FOOTER_ID = """
## Format laporan audit

```text
Bagian: <nomor> <nama bagian>
Punya: <jumlah>
Belum: <jumlah>
Urutan:
1. <nama item>
2. <nama item>
```
"""

FOOTER_EN = """
## Audit report format

```text
Section: <number> <section name>
Have: <count>
Missing: <count>
Order:
1. <item name>
2. <item name>
```
"""


def load() -> dict:
    return json.loads(DATA.read_text(encoding="utf-8"))


def summary_table(sections: list[dict], labels: tuple[str, str, str], heading: str) -> str:
    total_items = sum(len(s["items"]) for s in sections)
    total_have = sum(len(s["have"]) for s in sections)
    total_missing = sum(len(s["missing"]) for s in sections)
    lines = [
        heading,
        "",
        f"| Section | {labels[0]} | {labels[1]} | {labels[2]} |",
        "|---|--:|--:|--:|",
    ]
    for section in sections:
        lines.append(
            f"| {section['id']} | {len(section['items'])} | "
            f"{len(section['have'])} | {len(section['missing'])} |"
        )
    lines.append(
        f"| **Total** | **{total_items}** | **{total_have}** | **{total_missing}** |"
    )
    return "\n".join(lines)


def render(lang: str) -> str:
    data = load()
    sections = data["sections"]
    if lang == "id":
        head = f"""# Integra — konteks proyek

File ini dihasilkan otomatis oleh `scripts/build_context.py` dari `data/checklist.json`.
Jangan diedit manual. Repo: {REPO}

## Apa ini

Konteks proyek dan checklist kelengkapan untuk membangun website dan aplikasi.
Dibuat supaya AI agent dan manusia memakai pemahaman yang sama tentang apa yang
dibangun, untuk siapa, dan apa yang masih kurang.
"""
        rules, footer = RULES_ID + "\n" + STACK_ID, FOOTER_ID
        summary = summary_table(sections, ("Item", "Punya", "Belum"), "## Ringkasan")
        have_label, missing_label = "Punya", "Belum"
        item_word, order_title = "Item", "Urutan pengerjaan"
    else:
        head = f"""# Integra — project context

Generated by `scripts/build_context.py` from `data/checklist.json`.
Do not edit by hand. Repo: {REPO}

## What this is

Project context and a product completeness checklist for building websites and apps.
It exists so that AI agents and humans share one understanding of what is being
built, for whom, and what is still missing.
"""
        rules, footer = RULES_EN + "\n" + STACK_EN, FOOTER_EN
        summary = summary_table(sections, ("Items", "Have", "Missing"), "## Summary")
        have_label, missing_label = "Have", "Missing"
        item_word, order_title = "Item", "Order"

    parts = [head, rules, summary, "\n## Contents\n"]

    for section in sections:
        parts.append(f"## {section['id']}\n\n{section['title']}\n")
        parts.append(
            f"{item_word}: {len(section['items'])} — {have_label} "
            f"{len(section['have'])}, {missing_label} {len(section['missing'])}.\n"
        )
        parts.append(f"### {item_word}\n")
        parts.append("\n".join(f"- {item}" for item in section["items"]))
        parts.append("")
        if section.get("order"):
            parts.append(f"### {order_title}\n")
            parts.append("\n".join(f"{i}. {step}" for i, step in enumerate(section["order"], 1)))
            parts.append("")

    parts.append(footer)
    text = "\n".join(parts)
    return text if text.endswith("\n") else text + "\n"


def render_index() -> str:
    data = load()
    sections = data["sections"]
    total = sum(len(s["items"]) for s in sections)
    have = sum(len(s["have"]) for s in sections)
    lines = [
        "# Integra",
        "",
        "> Project context and a product completeness checklist for teams building with AI.",
        f"> {total} items across six sections. {have} proven, the rest missing. MIT.",
        "",
        "Integra gives an AI agent the project before it writes code: what is being",
        "built, for whom, and which parts are still unfinished. Items are one feature",
        "per line, each marked Have (proven working) or Missing (absent, partial, broken).",
        "",
        "## Files",
        "",
        f"- [Full context, English]({REPO}/raw/main/llms-full.txt): every section, every item, the order to build in.",
        f"- [Full context, Indonesian]({REPO}/raw/main/context/integra-context.md): same content, Indonesian prose.",
        f"- [Working rules]({REPO}/raw/main/AGENTS.md): what an agent may and may not do.",
        f"- [Data]({REPO}/raw/main/data/checklist.json): machine source, six sections.",
        f"- [Prompt templates]({REPO}/raw/main/docs/prompt-templates.md): per-task prompts.",
        f"- [How to use]({REPO}/raw/main/docs/how-to-use.md): audit format and evidence rules.",
        f"- [Stack]({REPO}/raw/main/docs/stack.md): where every infrastructure layer lives — hosting, database, storage, egress/IP/proxy — distilled from the fullstack-needs research (13 sections, 160 needs, 1,000 provider entries).",
        "",
        "## Usage rules",
        "",
        "1. Work only on the section relevant to the task.",
        "2. Do not invent items. Propose them instead.",
        "3. `Have` requires proof; otherwise the item is `Missing`.",
        "4. One status per item; Have items never appear in an order.",
        "5. Cite the section number (01-06).",
        "6. Never sum section scores into one number.",
        "7. Infrastructure is decided per layer before code (see Stack): provider, quota ceiling, expected load, backup lane. Quota is measured before load is placed.",
        "",
        "## Optional",
        "",
        f"- [{REPO}]({REPO}): repository, issues, roadmap.",
        "",
    ]
    return "\n".join(lines)


def render_checklist(section: dict) -> str:
    have = set(section["have"])
    number = section["id"][:2]
    lines = [
        f"# {number}. {section['title']}",
        "",
        f"{len(section['items'])} item — {len(section['have'])} Punya, "
        f"{len(section['missing'])} Belum.",
        "",
        "File ini dihasilkan otomatis oleh `scripts/build_context.py` dari "
        "`data/checklist.json`. Jangan diedit manual; ubah JSON-nya, lalu "
        "jalankan generatornya.",
        "",
        "## Item",
        "",
    ]
    for item in section["items"]:
        mark = "x" if item in have else " "
        lines.append(f"- [{mark}] {item}")
    if section.get("order"):
        lines += ["", "## Urutan pengerjaan", ""]
        lines += [f"{i}. {step}" for i, step in enumerate(section["order"], 1)]
    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    data = load()
    texts = {
        "md": render("id"),
        "full": render("en"),
        "index": render_index(),
    }
    outputs = dict(OUTPUTS)
    for section in data["sections"]:
        key = f"checklist-{section['id']}"
        outputs[key] = ROOT / "checklist" / f"{section['id']}.md"
        texts[key] = render_checklist(section)

    if "--check" in argv:
        stale = []
        for key, path in outputs.items():
            current = path.read_text(encoding="utf-8") if path.is_file() else ""
            if current != texts[key]:
                stale.append(path.relative_to(ROOT))
        if stale:
            for path in stale:
                print(f"STALE: {path}")
            print("Jalankan: python3 scripts/build_context.py")
            return 1
        print("OK: semua file konteks mutakhir")
        return 0

    for key, path in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(texts[key], encoding="utf-8")
        print(f"ditulis: {path.relative_to(ROOT)} ({len(texts[key])} karakter)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
