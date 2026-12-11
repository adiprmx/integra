<img src="docs/assets/banner.svg" alt="Integra — project context and completeness checklist" width="100%">

<p align="center">
  <a href="https://github.com/adiprmx/integra/actions/workflows/validate.yml"><img src="https://github.com/adiprmx/integra/actions/workflows/validate.yml/badge.svg" alt="validate"></a>
  <a href="https://github.com/adiprmx/integra/releases"><img src="https://img.shields.io/github/v/release/adiprmx/integra" alt="release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="license: MIT"></a>
  <a href="llms.txt"><img src="https://img.shields.io/badge/llms.txt-ready-8a6d3b.svg" alt="llms.txt ready"></a>
</p>

<p align="center">
  <strong>English</strong> · <a href="README-ID.md">Bahasa Indonesia</a>
</p>

> **Give the agent the project before it writes the code.**
> 790 product items in six sections, each with a status — so "finished"
> stops being an opinion.

| **790** items | **6** sections | **38** proven Have | **0** dependencies |
|:---:|:---:|:---:|:---:|
| one capability each | shell → cross-cutting | proof, not promises | Python standard library |

Every coding session with a model starts with the same gap. It can write the
component; it does not know <mark>what the product is</mark>, <mark>who uses
it</mark>, or <mark>what already works</mark>. So it fills the gap with a
plausible dashboard: a billing page nobody asked for, four fonts in one empty
state, toggles wired to nothing.

**Integra is the missing input.** A context file that says what the six
sections are, and 790 items with a status an agent can act on.

> [!IMPORTANT]
> **Have** means proven in the running product. Unproven means **Missing** —
> no exceptions, no rounding up. That is why the number is **38**, not 790.

## Two halves, one product — read this first

You do not need to hunt for anything. Integra is **two connected halves**:

| | **Integra** (this repo) | **fullstack-needs** (the research behind it) |
|---|---|---|
| Answers | **What** must exist in the product | **Where** every layer lives |
| Contains | 790 items, six sections, Have/Missing/Order | 160 infrastructure needs, 1,000 provider entries with free tiers and verdicts |
| Covers | shell, landing, onboarding, dashboard, developer, cross-cutting | hosting, database, storage, KV/cache, auth, queue, email, payments, AI, **egress/IP/proxy**, DNS, observability |
| You use it to | know what is missing and what to build first | know where to put it, its quota ceiling, and its backup lane |

The short version of the second half lives in [`docs/stack.md`](docs/stack.md)
— layer by layer, decided before code, quota measured before load is placed.
The full hunt: [github.com/adiprmx/fullstack-needs](https://github.com/adiprmx/fullstack-needs).

> [!NOTE]
> One sentence from you → the checklist decides the product's completeness →
> the stack map decides every layer's home → built in waves, anti-gimmick.

## Copy. Paste. Done.

No install. No clone. Two prompts — pick yours, fill the blanks, paste into
ChatGPT, Claude, Gemini, any AI that can fetch a URL, and send.

### ⚡ One sentence, whole product — the fast lane

Say it like you would say it to a person. The prompt does the rest:

```text
Build me a modern full-stack website for <anything you can imagine>.

Read this project context first and follow it as your build contract:
https://raw.githubusercontent.com/adiprmx/integra/main/llms-full.txt

Rules, no exceptions:
1. Decide the stack yourself — modern, free-tier friendly, one repo.
   State your choices in a short table, then build. Ask me only when a
   decision truly blocks you.
2. Build from the checklist, section by section, Order number 1 first:
   shell, landing, onboarding, dashboard, developer-facing, cross-cutting.
3. ANTI-GIMMICK GUARANTEE: everything real or it does not ship. Real
   database, real auth, real data flowing end to end. No fake stats, no
   dead buttons, no placeholder pages dressed as features. If something
   is not built yet, say "Missing" — never fake a Have.
4. Every item you claim Have must be proven: run it, click it, test it.
   Report per section: Have with proof, Missing, next Order.
5. Ship quality from the start: responsive, accessible, fast, secure
   headers, error and empty states, tests for the critical flows.
6. Work in waves and report after each section. Do not stop at a mockup.
7. Infrastructure is decided per layer before code: hosting, database,
   storage, auth, cache, queue, email, egress/IP/proxy, observability.
   For each layer state provider, quota ceiling, expected load, and the
   backup lane. Quota is measured before load is placed.
8. The checklist is the floor, never the ceiling. My idea has no limits:
   invent the product-specific features it deserves, propose them as
   additions, and build the ones that make it unmistakably mine.
```

A school is only an example. A marketplace for night-market stalls, a
telescope club, a family archive, something nobody has named yet — the
sentence is yours, the rules hold for all of them.

Examples only — ideas are unlimited, and the prompt says so to the agent.
More ready-made sentences: [`docs/prompt-templates.md`](docs/prompt-templates.md).

### 🌱 Starting a new project

```text
I am starting a new product: <name> — <one sentence on what it is>.
Target user: <who>.

Read this project context first:
https://raw.githubusercontent.com/adiprmx/integra/main/llms-full.txt

Plan the build from the checklist: tell me which sections we build in
which order, and why. Then start with section 01 (shell global) and
02 (landing): build the Missing items in Order, number 1 first, one
item at a time. After each item, tell me how to prove it works and
mark it Have only once proven. Never invent checklist items — if my
idea needs something outside the checklist, say so and propose it.
Stop after each section and wait for me.
```

### 🏗️ Already have a project

```text
You are building <product name>: <one sentence on what it is>.

Read this project context first:
https://raw.githubusercontent.com/adiprmx/integra/main/llms-full.txt

Then audit my product against the checklist, one section at a time,
starting with the section that matters most for my product. For each
section report exactly: Have (only with proof), Missing, and Order —
the Missing items ranked by user impact, number 1 first. Never invent
checklist items. After the audit, build Order number 1 and tell me how
to prove it works. Then stop and wait for me.
```

That is the whole product. Everything below is for people who want the
machinery: their own status file, per-section prompts, exports.

## How it works

```mermaid
flowchart TD
    A[Agent reads the context] --> B[Pick one section]
    B --> C[Audit: Have or Missing, with proof]
    C --> D[Work the Order, number 1 first]
    D --> E[Prove it in the product]
    E --> C
```

One section at a time. <ins>Never all 790 at once.</ins> A polished shell with
broken onboarding still loses every user at signup — read the six scores,
not the total.

## Using it

| Route | How |
|---|---|
| **Coding agent** | Clone the repo and open it. Claude Code, Codex, Cursor, Windsurf, Copilot, Aider and Gemini CLI each read their own entry file; all of them point at [`AGENTS.md`](AGENTS.md). |
| **Chat window** | Paste the prompt below. Works with anything that can fetch a URL. |
| **URL fetcher** | [`llms.txt`](llms.txt) is the index ([llmstxt.org](https://llmstxt.org)); [`llms-full.txt`](llms-full.txt) is the whole context in one request. |

```text
Read this project context: https://raw.githubusercontent.com/adiprmx/integra/main/llms-full.txt
Then: <your task>.

Work only on the relevant section. Do not invent checklist items — say if
something is missing. Mark an item Have only with proof, otherwise Missing.
Report per section: Have, Missing, Order.
```

### Use it for your own product — 2 minutes

The status in this repo belongs to one product. Make it yours:

```bash
git clone https://github.com/adiprmx/integra && cd integra
python3 scripts/audit.py --reset        # blank status: 0 Have, 790 Missing
python3 scripts/audit.py --section 03   # answer y/n per item, one section
```

`audit.py` writes the JSON, regenerates every generated file, and updates
the README tables. Ragu means Missing — answer `y` only for what you have
proven in your running product.

<details>
<summary><strong>Entry file per tool</strong> — every agent lands on the same rules</summary>

| File | Tool |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) | Claude Code |
| [`GEMINI.md`](GEMINI.md) | Gemini CLI |
| [`.cursorrules`](.cursorrules) | Cursor |
| [`.windsurfrules`](.windsurfrules) | Windsurf |
| [`.github/copilot-instructions.md`](.github/copilot-instructions.md) | Copilot |
| [`.aider.conf.yml`](.aider.conf.yml) | Aider |
| [`AGENTS.md`](AGENTS.md) | Codex and everything else |

</details>

## The six sections

<img src="docs/assets/status.svg" alt="Have per section: 5.1%, 11.8%, 1.6%, 4.0%, 3.7%, 3.5%, overall 4.8%" width="100%">

| # | Section | Items | Have | Missing | Score |
|:--:|---|--:|--:|--:|---|
| 01 | [Shell global](checklist/01-shell-global.md) | 117 | 6 | 111 | `█░░░░░░░░░` 5.1% |
| 02 | [Landing / marketing](checklist/02-landing-marketing.md) | 119 | 14 | 105 | `█░░░░░░░░░` 11.8% |
| 03 | [Onboarding](checklist/03-onboarding.md) | 126 | 2 | 124 | `░░░░░░░░░░` 1.6% |
| 04 | [Dashboard](checklist/04-dashboard-aplikasi.md) | 151 | 6 | 145 | `░░░░░░░░░░` 4.0% |
| 05 | [Developer-facing](checklist/05-developer-facing.md) | 134 | 5 | 129 | `░░░░░░░░░░` 3.7% |
| 06 | [Cross-cutting](checklist/06-lintas-potong.md) | 143 | 5 | 138 | `░░░░░░░░░░` 3.5% |
| | **Total** | **790** | **38** | **752** | **4.8%** |

The numbers come from `data/checklist.json` and are checked in CI. Edit the
JSON without updating this table and the build fails.

### Next up — Order number 1 in every section

| # | Build this first |
|:--:|---|
| 01 | breadcrumb untuk halaman bertingkat |
| 02 | headline menyatakan proposisi nilai produk |
| 03 | daftar dengan email dan kata sandi |
| 04 | ringkasan KPI utama di halaman awal dashboard |
| 05 | pembuatan endpoint webhook |
| 06 | gambar Open Graph untuk setiap halaman publik |

## How status works

Three words, and the rest of the repo follows from them:

- ✓ **Have** — the item exists in the running product and works when used.
- ✗ **Missing** — absent, half-built, or broken on click.
- <kbd>1</kbd> <kbd>2</kbd> <kbd>3</kbd> **Order** — the ranking of Missing
  items inside a section, number 1 first.

An audit reports exactly that, per section:

```diff
  Section: 02 Landing / marketing
+ Have: 14    — proven in the product
- Missing: 75 — absent, partial, or broken
  Order:
  1. headline menyatakan proposisi nilai produk
  2. halaman harga produk
  3. demo interaktif tanpa perlu mendaftar
```

> [!TIP]
> Score a section as **Have ÷ items in that section**. Never sum the six
> scores into one number — a complete section never compensates for an
> empty one.

## Repository structure

```text
data/        checklist.json (source of truth: 790 items, status, order), schema.json
checklist/   the six sections as checkbox lists, generated from the JSON
context/     integra-context.md — the whole checklist as one paste-ready file
llms.txt     index for anything that fetches URLs; llms-full.txt is the full context
docs/        how to audit, glossary, agent rules, prompt templates, stack, assets/
scripts/     audit.py, validate.py, build_context.py, export.py — standard library only
tests/       16 unittest cases
i18n/id/     Indonesian mirror of every document
AGENTS.md    working rules every AI agent reads first
README-ID.md Indonesian README; CHANGELOG / ROADMAP / CONTRIBUTING /
             SECURITY / SUPPORT / CODE_OF_CONDUCT at the root, as usual
.github/     CI workflow, issue forms, pull request template, Dependabot
```

> [!NOTE]
> `checklist/*.md`, `context/integra-context.md`, `llms.txt` and
> `llms-full.txt` are **generated** from `data/checklist.json`. Change the
> JSON, run `python3 scripts/build_context.py`, commit both.

## Running the checks

```bash
python3 scripts/validate.py                 # data, README numbers, links, language pairs
python3 scripts/build_context.py --check    # generated files match the JSON
python3 -m unittest discover -s tests -v    # 16 tests
```

No dependencies, no build step. Python 3 standard library.

## Contributing

Small, concrete issues are the useful ones: a duplicated item, a word spelled
differently between JSON and Markdown, or a missing item that breaks an
obvious flow like password reset or export.

```bash
git clone https://github.com/adiprmx/integra && cd integra
python3 scripts/validate.py
```

One pull request, one topic. [`CONTRIBUTING.md`](CONTRIBUTING.md) has the item
rules, commit format, and what the validator rejects. Review takes a few
days; the repo is maintained by one person.

## Languages

English is the default. Every document has an Indonesian counterpart under
[`i18n/id/`](i18n/id), and CI fails if one goes missing.
[README-ID.md](README-ID.md) is the Indonesian README.

The 790 items themselves are in Indonesian, the language they were written
and reviewed in. They are short technical labels, so agents handle them
without translation.

## License

[MIT](LICENSE). Use it, fork it, ship it commercially. Keep the license file.

<p align="center"><sub>Integra — from Latin <em>integrare</em>: to make whole. A product with a polished shell and broken onboarding is not whole.</sub></p>
