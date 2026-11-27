<div align="center">

<img src="docs/assets/banner.svg" alt="Integra — project context and a product completeness checklist" width="100%">

**Project context and a 1006-item completeness checklist, so an agent knows what you are building before it writes the code.**

[![MIT](https://img.shields.io/badge/license-MIT-3ecf8e?style=flat-square)](LICENSE)
[![1006 items](https://img.shields.io/badge/items-1006-818cf8?style=flat-square)](data/checklist.json)
[![6 sections](https://img.shields.io/badge/sections-6-22d3ee?style=flat-square)](checklist)
[![CI](https://img.shields.io/github/actions/workflow/status/adiprmx/integra/validate.yml?style=flat-square&label=ci&color=3ecf8e)](https://github.com/adiprmx/integra/actions/workflows/validate.yml)
[![Bilingual](https://img.shields.io/badge/docs-EN%20%2F%20ID-c084fc?style=flat-square)](README-ID.md)

[English](README.md) · [Bahasa Indonesia](README-ID.md) · [Why](#why-this-exists) · [Contents](#contents) · [Quickstart](#quickstart) · [For agents](#for-ai-agents) · [Status](#where-it-stands) · [Contributing](#contributing)

</div>

---

> The model can write the code. What it cannot do is know what the product is, who uses it, and how much of it already works. That missing input comes back as confident filler: a billing page nobody asked for, four fonts in one empty state, settings toggles wired to nothing.

## Why this exists

AI coding tools are good at producing local output and bad at holding a product in their head. So the first thing built is always a dashboard-shaped guess, and the second thing built is a rewrite.

Integra fixes the input. It ships two artifacts in one repo:

- **A context file.** States the product, its six sections, and what each section covers. One read, no guessing.
- **A checklist.** 1006 items, one feature per line, each either Have or Missing. "Is this finished?" becomes a question with an answer.

Neither half works alone. A checklist without context produces wrong features done well. Context without a checklist produces good intentions with no finish line.

## The four words

| Term | Definition |
|---|---|
| **Item** | One feature, one line. 1006 of them across six sections. |
| **Have** | Exists in the running product and works when used. Proven, not planned. |
| **Missing** | Absent, half-built, or present but broken. The default. |
| **Order** | Ranked list per section: which Missing items to build first, number 1 first. |

Everything in the repo is downstream of those four words. If a rule ever seems ambiguous, the definitions above win.

## Contents

| # | Section | Items | Have | Missing | Score |
|:--:|---|--:|--:|--:|--:|
| 01 | [Shell global](checklist/01-shell-global.md) | 125 | 6 | 111 | 4.8% |
| 02 | [Landing / marketing](checklist/02-landing-marketing.md) | 160 | 13 | 147 | 8.1% |
| 03 | [Onboarding](checklist/03-onboarding.md) | 156 | 1 | 146 | 0.6% |
| 04 | [Dashboard](checklist/04-dashboard-aplikasi.md) | 211 | 5 | 200 | 2.4% |
| 05 | [Developer-facing](checklist/05-developer-facing.md) | 164 | 5 | 155 | 3.0% |
| 06 | [Cross-cutting](checklist/06-lintas-potong.md) | 190 | 5 | 184 | 2.6% |
| | **Total** | **1006** | **35** | **943** | **3.5%** |

Counts are read from [`data/checklist.json`](data/checklist.json) and checked in CI. Edit the JSON without updating this table and the build fails.

## Quickstart

Three steps, about ten minutes for one section.

1. **Read the context.** [`context/integra-context.md`](context/integra-context.md) holds every section, every item, and the order to work in. One pass, top to bottom.
2. **Pick one section.** Six sections is the product. Take the one with the worst score, or the one blocking launch. Never start with all 1006.
3. **Work the order.** Each section ranks its Missing items. Build number 1, then 2, then 3. Stop when the section reaches the score you need.

A full audit of one product, with the exact reporting format and evidence rules, is in [`docs/how-to-use.md`](docs/how-to-use.md).

## For AI agents

Paste this at the top of a session:

```text
Read this project context before writing any code:
https://raw.githubusercontent.com/adiprmx/integra/main/context/integra-context.md

Then do: <your task>.

Rules: work only on the section that matters here. Do not invent checklist
items — if something is missing from the list, say so and propose it.
Report status per section as Have / Missing / Order, and never mark
something Have without proof.
```

The reply names section numbers and item text from the file. When the agent cannot find an item, the rules force it to say so rather than invent one.

| File | Role |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Working rules: source of truth, what not to invent, audit report format. |
| [`context/integra-context.md`](context/integra-context.md) | Everything in one generated file, ~29 KB. |
| [`data/checklist.json`](data/checklist.json) | Machine source. If it disagrees with the Markdown, the JSON wins. |
| [`docs/prompt-templates.md`](docs/prompt-templates.md) | Ready-to-paste prompts: landing, onboarding, dashboard, API docs, audit, release check. |

<details>
<summary>What an agent should refuse to do</summary>

| Temptation | Correct behaviour |
|---|---|
| Add "saved cards" because it feels useful | Not in the list. Propose it, do not build it. |
| Mark a feature Have because code exists | Mark Have only after using it in the running product. |
| Invent a seventh section for mobile | Six sections are fixed. Use section 06 for cross-cutting work. |
| Rewrite the checklist to match the build | The checklist is the target, not a description of the current state. |

</details>

## Works with any AI

No install, no account, no plugin. Every tool gets a pointer file it already looks for, and all of them end up in the same rules.

| Tool | Reads automatically | If it does not |
|---|---|---|
| Claude Code | `CLAUDE.md` → [`AGENTS.md`](AGENTS.md) | nothing to do |
| Codex / OpenAI CLI | [`AGENTS.md`](AGENTS.md) | nothing to do |
| Cursor | `.cursorrules` | keep the repo open, it reads the root check-in file |
| Windsurf | `.windsurfrules` | same |
| Copilot Chat | `.github/copilot-instructions.md` | same |
| Gemini CLI | `GEMINI.md` | same |
| Aider | `.aider.conf.yml` (`AGENTS.md`, `llms.txt`) | same |
| ChatGPT / Claude / Gemini web | nothing, no repo access | paste the prompt above, or attach [`llms-full.txt`](llms-full.txt) |
| Any agent that can fetch a URL | [`llms.txt`](llms.txt) index, then [`llms-full.txt`](llms-full.txt) | one fetch, 29 KB, done |

[`llms.txt`](llms.txt) follows the [llmstxt.org](https://llmstxt.org) convention: a short index any model can read, with links to the full context. That is the surface that works when you cannot clone the repo and have no tool integration.

Nothing is enforced by a plugin. The entry files are checked in CI, so they cannot silently drift from `AGENTS.md`.

## How it works

<img src="docs/assets/alur.svg" alt="Send the context, pick one section, work the order" width="100%">

The loop is identical every time: one context file in, one section scoped, one ordered list out. Same plan on Monday with you, same plan on Tuesday with a fresh agent. Every claim it makes can be checked against the file.

## Where it stands

<img src="docs/assets/status.svg" alt="Have per section: 01 4.8%, 02 8.1%, 03 0.6%, 04 2.4%, 05 3.0%, 06 2.6%" width="100%">

35 of 1006. That is the honest number, and it is low on purpose.

An item counts as **Have** only when it exists and works. Not when it is in a Figma file, not when it is checked off in a planning doc, not when the AI said it built it. Everything else is **Missing**, including features that render but fail on click.

Auditing your own product, the first hour moves fast and the rest crawls. Expected: the first pass catches obvious gaps, the rest catches items that need a real edge case to notice.

## Scoring

Section score = `Have ÷ items`. Read the six section scores, not the total. A polished shell with broken onboarding averages out to something respectable, and the product still loses every user at signup.

The repo-wide 3.5% is context, not a target.

## Principles

1. **One concept, one item.** If an item needs the word "and" to describe it, it is two items.
2. **Have needs proof.** Unproven is Missing. This is the only rule that keeps the numbers honest.
3. **Six sections, forever.** Growth happens inside sections, not by adding a seventh.
4. **Order beats backlog.** A ranked list of what is missing is worth more than a longer list of what could exist.
5. **No runtime, no dependencies.** Documents and standard-library Python. It runs anywhere, forever.

## What this is not

Not a SaaS, not a template pack, not a linter for your UI. There is nothing to install and no account to create. It is a set of files an agent can read and a human can argue with.

## Repo layout

```text
integra/
├── README.md / README-ID.md                    English and Indonesian
├── AGENTS.md / AGENTS-ID.md                    working rules for AI agents
├── CLAUDE.md · GEMINI.md · .cursorrules        per-tool entry points
├── .windsurfrules · .aider.conf.yml
├── llms.txt · llms-full.txt                    llmstxt.org index and full context
├── CONTRIBUTING.md / CONTRIBUTING-ID.md
├── CODE_OF_CONDUCT.md / CODE_OF_CONDUCT-ID.md
├── SECURITY.md / SECURITY-ID.md
├── SUPPORT.md / SUPPORT-ID.md
├── ROADMAP.md / ROADMAP-ID.md
├── CHANGELOG.md / CHANGELOG-ID.md
├── context/
│   └── integra-context.md    one-file context, generated, do not hand-edit
├── data/
│   ├── checklist.json        source of truth
│   └── schema.json           JSON Schema for the above
├── checklist/                six Markdown files, one per section
├── docs/
│   ├── assets/               banner, flow diagram, status chart (SVG)
│   ├── how-to-use.md / how-to-use-ID.md
│   ├── glossary.md / glossary-ID.md
│   ├── ai-instructions.md / ai-instructions-ID.md
│   └── prompt-templates.md / prompt-templates-ID.md
├── scripts/
│   ├── validate.py           structure, README numbers, duplicates, links, language pairs, agent entry points
│   ├── build_context.py      regenerates context file plus llms.txt / llms-full.txt
│   └── export.py             CSV / JSON / Markdown, per section
├── tests/
│   └── test_validate.py      stdlib unittest, 12 tests
└── .github/                  issue forms, PR template, dependabot, CI
```

## Languages

English is the default; every document has an `-ID.md` twin in the same folder. Both are maintained together, and CI fails if a pair is missing.

The 1006 items stay in Indonesian, the language they were written and reviewed in. They are short technical labels (`command palette`, `webhook delivery log`, `empty state`), so agents work with them without translation. Item-level English lives in the [roadmap](ROADMAP.md).

## Contributing

Good first issues are small and concrete: a duplicated item, a spelling that differs between JSON and Markdown, or a missing item whose absence breaks an obvious flow (export, password reset, failed payment).

```bash
git clone https://github.com/adiprmx/integra && cd integra
python3 scripts/validate.py                       # must pass
python3 scripts/build_context.py                   # after editing the JSON
python3 -m unittest discover -s tests -v
```

One pull request, one topic. Change `data/checklist.json` and you must change the matching Markdown in the same PR, or CI fails. [`CONTRIBUTING.md`](CONTRIBUTING.md) defines item granularity, commit format, and what the validator rejects.

Maintainer is one person, so reviews take a few days.

## License

MIT. Use it commercially, fork it, ship it. Keep the license file and you are done.
