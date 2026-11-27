# AI agent instructions

Bahasa Indonesia: [`docs/ai-instructions.md`](../i18n/id/docs/ai-instructions.md)

These rules apply to any AI agent that reads, audits or edits this repo. The short version is [`AGENTS.md`](../AGENTS.md).

## Source of truth

| Priority | File | Role |
|---|---|---|
| 1 | `data/checklist.json` | Machine source. If JSON and Markdown differ, JSON wins. |
| 2 | `checklist/*.md` | Human source: the version people read and tick. |
| 3 | `context/integra-context.md` | Generated combined context. Do not hand-edit. |
| 4 | `docs/how-to-use.md`, `docs/glossary.md` | How to audit, what terms mean. |

## Rules that do not bend

- **Do not invent items.** Only items listed in `data/checklist.json` and `checklist/*.md`.
- **Do not add a section.** Six exist, and a seventh is never allowed:
  - 01 Shell global
  - 02 Landing / marketing
  - 03 Onboarding
  - 04 Dashboard
  - 05 Developer-facing
  - 06 Cross-cutting
- **Do not claim an item exists without proof.** `Have` only when the item is present and working in the audited product. Otherwise `Missing`.
- **Do not change the official numbers without evidence.** Current: 1006 items, 35 Have, 943 Missing. They change only through a reviewed pull request that passes the validator.

## Audit reporting

1. Report in the Have / Missing / Order format, same as the checklist.
2. Cite the section number (01–06), not only the name.
3. One status per item.
4. Have items never appear in Order. Order contains Missing items only, numbered from 1.
5. Include Have and Missing counts for the audited section.

```text
Section: 01 Shell global
Have: <count>
Missing: <count>
Order:
1. <item name>
2. <item name>
3. <item name>
```

## Proposing changes

- New items go through the **New item** issue form (`.github/ISSUE_TEMPLATE/new_item.yml`).
- Corrections go through the **Correction** issue form (`.github/ISSUE_TEMPLATE/correction.yml`).
- Content changes to the checklist go through a pull request using the repo's PR template.
- Never edit `data/checklist.json` or `checklist/*.md` directly on the default branch.

## Verification commands

```bash
python3 scripts/validate.py                       # structure, README numbers, duplicates, links
python3 scripts/build_context.py                  # regenerate context/integra-context.md
python3 scripts/build_context.py --check          # confirm the context is current
python3 -m unittest discover -s tests -v          # script tests
python3 scripts/export.py --format csv --section 03
```

If you change `data/checklist.json`, run `build_context.py` and include the regenerated file in the same pull request. CI fails otherwise.

## Prompt templates

Per-task prompts (landing, onboarding, dashboard, developer docs, audit, release readiness) live in [`prompt-templates.md`](prompt-templates.md).
