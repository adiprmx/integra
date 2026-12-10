# Integra

[![validate](https://github.com/adiprmx/integra/actions/workflows/validate.yml/badge.svg)](https://github.com/adiprmx/integra/actions/workflows/validate.yml)
[![release](https://img.shields.io/github/v/release/adiprmx/integra)](https://github.com/adiprmx/integra/releases)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A checklist of 594 product items in six sections, plus the context an AI needs to know which ones are still missing.

<img src="docs/assets/status.svg" alt="Have per section: 6.9%, 15.7%, 2.2%, 5.2%, 4.9%, 4.6%, overall 6.4%" width="100%">

Every coding session with a model starts with the same gap. It can write the component; it does not know what the product is, who uses it, or what already works. So it fills the gap with a plausible dashboard: a billing page nobody asked for, four fonts in one empty state, toggles wired to nothing.

This repo is the missing input. A context file that says what the six sections are, and 594 items with a status so "finished" stops being an opinion.

## Using it

**With a coding agent** — Claude Code, Codex, Cursor, Windsurf, Copilot, Aider, Gemini CLI. Clone the repo and open it. Each tool reads its own entry file, all of them point at [`AGENTS.md`](AGENTS.md):

```text
CLAUDE.md                     Claude Code
GEMINI.md                     Gemini CLI
.cursorrules                  Cursor
.windsurfrules                Windsurf
.github/copilot-instructions.md  Copilot
.aider.conf.yml               Aider
AGENTS.md                     Codex and everything else
```

**With a chat window** — ChatGPT, Claude, Gemini, anything without repo access. Paste this and add your task:

```text
Read this project context: https://raw.githubusercontent.com/adiprmx/integra/main/llms-full.txt
Then: <your task>.

Work only on the relevant section. Do not invent checklist items — say if
something is missing. Mark an item Have only with proof, otherwise Missing.
Report per section: Have, Missing, Order.
```

**With anything that fetches URLs** — [`llms.txt`](llms.txt) is the index ([llmstxt.org](https://llmstxt.org)), [`llms-full.txt`](llms-full.txt) is the whole context in one request.

## What is inside

```text
data/        checklist.json (source of truth: 594 items, status, order), schema.json
checklist/   the six sections as checkbox lists, generated from the JSON
context/     integra-context.md — the whole checklist as one paste-ready file
llms.txt     index for anything that fetches URLs; llms-full.txt is the full context
docs/        how to audit, glossary, agent rules, prompt templates, assets/
scripts/     validate.py, build_context.py, export.py — standard library only
tests/       14 unittest cases
i18n/id/     Indonesian mirror of every document
AGENTS.md    working rules every AI agent reads first (CLAUDE.md, GEMINI.md,
             .cursorrules, .windsurfrules, Copilot and Aider entry files point here)
README-ID.md Indonesian README; CHANGELOG / ROADMAP / CONTRIBUTING /
             SECURITY / SUPPORT / CODE_OF_CONDUCT at the root, as usual
.github/     CI workflow, issue forms, pull request template, Dependabot
```

| # | Section | Items | Have | Missing |
|:--:|---|--:|--:|--:|
| 01 | [Shell global](checklist/01-shell-global.md) | 87 | 6 | 81 |
| 02 | [Landing / marketing](checklist/02-landing-marketing.md) | 89 | 14 | 75 |
| 03 | [Onboarding](checklist/03-onboarding.md) | 91 | 2 | 89 |
| 04 | [Dashboard](checklist/04-dashboard-aplikasi.md) | 116 | 6 | 110 |
| 05 | [Developer-facing](checklist/05-developer-facing.md) | 102 | 5 | 97 |
| 06 | [Cross-cutting](checklist/06-lintas-potong.md) | 109 | 5 | 104 |
| | **Total** | **594** | **38** | **556** |

The numbers come from `data/checklist.json` and are checked in CI. Edit the JSON without updating this table and the build fails.

## How status works

Three words, and the rest of the repo follows from them:

**Have** means the item exists in the running product and works when used. **Missing** means it is absent, half-built, or broken on click. **Order** is the ranking of Missing items inside a section, number 1 first.

An item is only Have when you have used it, not when it appears in a design file or a checklist in some other tool. That is why the number is 38 and not 594.

Score a section as Have divided by its items. Read the six scores, not the total — a polished shell with broken onboarding still loses every user at signup.

## Running the checks

```bash
python3 scripts/validate.py                 # data, README numbers, links, language pairs, entry files
python3 scripts/build_context.py --check    # context files match the JSON
python3 -m unittest discover -s tests -v    # 14 tests
```

No dependencies, no build step. Python 3 standard library.

## Contributing

Small, concrete issues are the useful ones: a duplicated item, a word spelled differently between JSON and Markdown, or a missing item that breaks an obvious flow like password reset or export.

```bash
git clone https://github.com/adiprmx/integra && cd integra
python3 scripts/validate.py
```

One pull request, one topic. Change `data/checklist.json`, then run `python3 scripts/build_context.py` so the generated Markdown and context files match. [`CONTRIBUTING.md`](CONTRIBUTING.md) has the item rules, commit format, and what the validator rejects.

Review takes a few days; the repo is maintained by one person.

## Languages

English is the default. Every document has an Indonesian counterpart under [`i18n/id/`](i18n/id), and CI fails if one goes missing. [README-ID.md](README-ID.md) is the Indonesian README.

The 594 items themselves are in Indonesian, the language they were written and reviewed in. They are short technical labels, so agents handle them without translation.

## License

[MIT](LICENSE). Use it, fork it, ship it commercially. Keep the license file.
