# AGENTS.md

Working rules for any AI agent (Claude Code, Codex, Cursor, Copilot, Gemini, others) that reads or edits this repo. Read this before doing anything.

Bahasa Indonesia: [`AGENTS.md`](i18n/id/AGENTS.md)

## What this repo is

Integra is a **project context file plus a product completeness checklist** for building websites and apps. There is no application here, no build step, no runtime, and no dependencies. The repo is documents and three Python scripts.

Its purpose: give an AI the same understanding a human has of what is being built, for whom, and what is still missing.

## Source of truth

| Priority | File | Role |
|---|---|---|
| 1 | `data/checklist.json` | Machine source. If JSON and Markdown disagree, the JSON is correct. |
| 2 | `checklist/*.md` | Human source, generated from the JSON. Six files, one per section. Do not hand-edit. |
| 3 | `context/integra-context.md` | Generated single-file context. Do not hand-edit. |
| 4 | `docs/*.md` | Usage, glossary, agent rules, prompt templates. |

## Six sections, no seventh

| # | Section | File | Items |
|:--:|---|---|--:|
| 01 | Shell global | `checklist/01-shell-global.md` | 87 |
| 02 | Landing / marketing | `checklist/02-landing-marketing.md` | 89 |
| 03 | Onboarding | `checklist/03-onboarding.md` | 91 |
| 04 | Dashboard | `checklist/04-dashboard-aplikasi.md` | 116 |
| 05 | Developer-facing | `checklist/05-developer-facing.md` | 102 |
| 06 | Cross-cutting | `checklist/06-lintas-potong.md` | 109 |

## Binding rules

1. **Do not invent items.** Only items present in `data/checklist.json` and `checklist/*.md`. Need a new one? Propose it in an issue; do not add it silently.
2. **Do not add a section.** Always six.
3. **Do not claim status without proof.** `Have` means the item exists in the running product and works. Unproven means `Missing`.
4. **One status per item, one section per item.** `have` and `missing` together must list every item exactly once, by exact item name; `order` lists Missing items only. The validator errors on any mismatch.
5. **Do not change the official numbers without evidence.** Current: 594 items, 38 Have, 556 Missing. They move only through a pull request that passes `scripts/validate.py`.
6. **Keep spelling identical** between `data/checklist.json` and `checklist/*.md`.
7. **One pull request, one topic.**

## Audit report format

```text
Section: 01 Shell global
Have: <count>
Missing: <count>
Order:
1. <item name>
2. <item name>
```

Always cite the section number (01–06), not only the name.

## Commands

```bash
python3 scripts/validate.py                       # required before commit
python3 scripts/build_context.py                  # after editing data/checklist.json
python3 scripts/build_context.py --check          # fail if context is stale
python3 -m unittest discover -s tests -v          # script tests
python3 scripts/export.py --format csv --section 03
```

## Limits

- No third-party dependencies. Python 3 standard library only.
- Do not modify `LICENSE`.
- Changes to `data/checklist.json` must ship with regenerated `checklist/*.md` and context files (`python3 scripts/build_context.py`).
- Item text stays in Indonesian. Only prose and prompts are bilingual; translating items is tracked in [`ROADMAP.md`](ROADMAP.md).
