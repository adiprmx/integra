<div align="center">

<img src="docs/assets/banner.svg" alt="Integra — project context and product completeness checklist" width="100%">

**Give the AI the project before it writes the code.**

1006 checklist items across six product sections, plus the context an agent needs to know what you are actually building.

[![License: MIT](https://img.shields.io/badge/license-MIT-3ecf8e.svg)](LICENSE)
[![Items](https://img.shields.io/badge/items-1006-818cf8.svg)](data/checklist.json)
[![Sections](https://img.shields.io/badge/sections-6-22d3ee.svg)](checklist)
[![CI](https://github.com/adiprmx/integra/actions/workflows/validate.yml/badge.svg)](https://github.com/adiprmx/integra/actions/workflows/validate.yml)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-c084fc.svg)](CONTRIBUTING.md)

[English](README.md) · [Bahasa Indonesia](README-ID.md)

[The problem](#the-problem) · [Contents](#contents) · [Quickstart](#quickstart) · [For AI agents](#for-ai-agents) · [Status](#where-it-stands) · [Contributing](#contributing)

</div>

## The problem

Ask an AI to build you a dashboard and watch what happens. The components look great. The data is fake. There is a billing page nobody asked for, an empty state that says "No data yet" in four different fonts, and a settings screen with toggles that do nothing.

The model can write code. What it cannot do is know what the product is, who uses it, and how much of it already works. That missing input comes back as confident filler.

Integra fixes the input. The repo holds two things:

- **Project context** — one file that states the product, its six sections, and what each section covers. An agent reads it once and stops guessing.
- **1006 checklist items** — one atomic feature per line. Each item is either Have or Missing. "Is this done?" has an answer.

## How to read the status

Three words carry the whole system, so here they are without decoration:

| Word | Definition |
|---|---|
| **Item** | One feature, written as one line. 1006 of them across six sections. |
| **Have** | The item exists in the product and works when used. Proven, not planned. |
| **Missing** | The item is absent, half-built, or present but broken. This is the default. |
| **Order** | A ranked list per section: which Missing items to build first, number 1 first. |

## Contents

| # | Section | Items | Have | Missing |
|:--:|---|--:|--:|--:|
| 01 | [Shell global](checklist/01-shell-global.md) | 125 | 6 | 111 |
| 02 | [Landing / marketing](checklist/02-landing-marketing.md) | 160 | 13 | 147 |
| 03 | [Onboarding](checklist/03-onboarding.md) | 156 | 1 | 146 |
| 04 | [Dashboard](checklist/04-dashboard-aplikasi.md) | 211 | 5 | 200 |
| 05 | [Developer-facing](checklist/05-developer-facing.md) | 164 | 5 | 155 |
| 06 | [Cross-cutting](checklist/06-lintas-potong.md) | 190 | 5 | 184 |
| | **Total** | **1006** | **35** | **943** |

The numbers above are generated from [`data/checklist.json`](data/checklist.json) and enforced in CI. Change the JSON without updating the table and the build goes red.

## Quickstart

Three steps, about ten minutes for one section.

1. **Read the context.** [`context/integra-context.md`](context/integra-context.md) is one generated file: what each section covers, every item, and the order to build in. Read it top to bottom once.
2. **Pick one section.** Six sections is the whole product. Pick the one with the worst score, or the one blocking launch. Do not start with all 1006.
3. **Work the order.** Each section lists its Missing items in priority order. Build number 1, then 2, then 3. Stop when the section reaches the score you need.

That is a first pass. For a scored audit of one product, with the exact reporting format, follow [`docs/how-to-use.md`](docs/how-to-use.md).

## For AI agents

Drop this at the top of the conversation:

```text
Read this project context before writing any code:
https://raw.githubusercontent.com/adiprmx/integra/main/context/integra-context.md

Then do: <your task>.

Rules: work only on the section that matters here. Do not invent checklist
items — if something is missing from the list, say so. Report status per
section as Have / Missing / Order, and never mark something Have without proof.
```

The reply you get back names section numbers and item text from the list. If the model cannot find an item, the rules tell it to say so instead of inventing one.

Files an agent should read, in order:

| File | Why |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Working rules: source of truth, what not to invent, how to report an audit. |
| [`context/integra-context.md`](context/integra-context.md) | Everything in one file, generated from the JSON. |
| [`data/checklist.json`](data/checklist.json) | Machine version. If JSON and Markdown disagree, JSON wins. |
| [`docs/prompt-templates.md`](docs/prompt-templates.md) | Ready-to-paste prompts for landing, onboarding, dashboard, API docs, audits. |

## How it works

<img src="docs/assets/alur.svg" alt="Send the context, pick one section, work the order" width="100%">

The loop is deliberately the same every time: one context file in, one section scoped, one ordered list out. You get the same plan whether it is you on a Monday or a fresh agent on a Tuesday, and every claim it makes can be checked against the file.

## Where it stands

<img src="docs/assets/status.svg" alt="Have per section: 01 4.8%, 02 8.1%, 03 0.6%, 04 2.4%, 05 3.0%, 06 2.6%" width="100%">

35 of 1006. That is the honest number, and it is low on purpose.

An item counts as **Have** only when it exists in the running product and works. Not when it is in a Figma file, not when it is checked off in a planning doc, not when the AI said it built it. Everything else is **Missing**, including features that render but fail on click.

When you audit your own product, the first hour moves fast and the rest crawls. That is expected: the first pass catches obvious gaps, the rest catches the items that need a real edge case to notice.

## Scoring

Score a section as `Have ÷ items`. Score the whole repo as the same math over 1006.

Read the six section scores, not the total. A polished shell with broken onboarding averages out to something respectable, and the product still loses every user at signup.

| Section | Score |
|---|--:|
| 01 Shell global | 4.8% |
| 02 Landing / marketing | 8.1% |
| 03 Onboarding | 0.6% |
| 04 Dashboard | 2.4% |
| 05 Developer-facing | 3.0% |
| 06 Cross-cutting | 2.6% |
| **All** | **3.5%** |

## Repo layout

```text
integra/
├── README.md / README-ID.md                    English and Indonesian
├── AGENTS.md / AGENTS-ID.md                    working rules for AI agents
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
│   ├── validate.py           structure, README numbers, duplicates, links
│   ├── build_context.py      regenerates the context file (--check in CI)
│   └── export.py             CSV / JSON / Markdown, per section
├── tests/
│   └── test_validate.py      stdlib unittest, 10 tests
└── .github/                  issue forms, PR template, dependabot, CI
```

## Languages

English is the default for every doc; each one has an `-ID.md` twin in the same folder (`README-ID.md`, `docs/glossary-ID.md`, and so on). Both versions are maintained together, and CI checks the pair exists.

The 1006 checklist items themselves stay in Indonesian, because that is the language they were written and reviewed in. Translating them is a separate pass, tracked in the [roadmap](ROADMAP.md). Items are short technical labels (`command palette`, `webhook delivery log`, `empty state`), so agents handle them without translation.

## Contributing

Good first issues are small and concrete: a duplicated item, a spelling that differs between the JSON and the Markdown, or a missing item whose absence breaks an obvious flow (export, password reset, failed payment).

```bash
git clone https://github.com/adiprmx/integra && cd integra
python3 scripts/validate.py                       # must pass
python3 scripts/build_context.py                   # after editing the JSON
python3 -m unittest discover -s tests -v
```

One pull request, one topic. If you change `data/checklist.json`, change the matching Markdown in the same PR, otherwise CI fails. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) before opening one: it defines item granularity, commit format, and what the validator rejects.

Maintainer is one person, so reviews take a few days.

## License

[MIT](LICENSE). Use it commercially, fork it, ship it. No attribution required beyond keeping the license file.
