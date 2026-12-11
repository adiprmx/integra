# How to use

Bahasa Indonesia: [`docs/how-to-use.md`](../i18n/id/docs/how-to-use.md)

This checklist audits one product: what exists, what does not, and what to build first. **790 items** across **six sections**:

| # | Section |
|---|---|
| 01 | Shell global |
| 02 | Landing / marketing |
| 03 | Onboarding |
| 04 | Dashboard |
| 05 | Developer-facing |
| 06 | Cross-cutting |

Current repo status: **38 Have, 752 Missing**.

<img src="assets/alur.svg" alt="Send the context, pick one section, work the order" width="100%">

## Result format

Every audit reports three columns:

- **Have** — the item exists and works in the product.
- **Missing** — the item is absent, half-built, or broken.
- **Order** — priority for Missing items, 1 first.

One item carries one status. Never mark Have without checking the product directly.

## Use it for your own product

The status in this repo belongs to one product. Reset it, then audit yours
section by section:

```bash
python3 scripts/audit.py --reset        # 0 Have, 790 Missing
python3 scripts/audit.py --section 03   # y/n per item; unsure means Missing
python3 scripts/validate.py             # everything still consistent
```

The script writes `data/checklist.json`, regenerates the checklist and
context files, and updates the README tables. Reorder each section's Order
afterwards by user impact.

## A 10-minute audit

### Minutes 0–2: pick a section

1. Choose one section (01–06). One audit covers one section.
2. Open its file in `checklist/`, for example `checklist/01-shell-global.md`.
3. Have the product ready: open it, log in if needed.

### Minutes 2–7: mark Have or Missing

1. Read items top to bottom.
2. Prove each one in the product: open the page, click it, run the flow.
3. Mark **Have** if it exists and works. Mark **Missing** if it is absent or broken.
4. If unsure, mark **Missing** and note why. Do not guess.
5. Do not add items during an audit. Note missing items separately and propose them through an issue form.

### Minutes 7–9: build the order

1. Collect every Missing item in that section.
2. Rank by user impact: whatever blocks core use comes first.
3. Number them 1, 2, 3. Have items never appear in Order.
4. When two items matter equally, do the faster one first.

### Minutes 9–10: report

```text
Section: 01 Shell global
Have: <count>
Missing: <count>
Order:
1. <item name>
2. <item name>
3. <item name>
```

Cite the section number (01–06), not only its name. Include the counts. Where you store the report is up to your team; this file only defines the format.

## Scoring

Section score = `Have ÷ items in that section`.

Do not sum section scores into one number. A complete section never compensates for an empty one.

Example: section 01 has 6 of 87 items = 6.9%. That percentage drives priority decisions. The repo-wide 6.4% is context, not a target.

## Export to a spreadsheet

```bash
python3 scripts/export.py --format csv > checklist.csv
python3 scripts/export.py --format csv --section 03 > onboarding.csv
python3 scripts/export.py --format json --section 05
```

Item status in exports: `have`, `missing`, or `unknown` (the item appears in neither list yet).

## For AI agents

Agents that help with an audit must follow [`ai-instructions.md`](ai-instructions.md). Terms are defined in [`glossary.md`](glossary.md). Paste-ready prompts live in [`prompt-templates.md`](prompt-templates.md).
