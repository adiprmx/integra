# Roadmap

Direction: become the context file an AI reads before it builds a web product. The checklist exists; the work now is making it easier for both machines and people to use.

Bahasa Indonesia: [`ROADMAP.md`](i18n/id/ROADMAP.md)

## Now — v2

- [x] 594 items across six sections, consistent between JSON and Markdown
- [x] v2 overhaul: 1006 items deduplicated to 594 unique capabilities, one item one section, Have/Missing mapped exactly per item (validator errors on any mismatch), AI/LLM and Indonesian-context items added
- [x] `AGENTS.md` as working rules for AI agents
- [x] `context/integra-context.md` as one paste-ready context file
- [x] Automated validator in CI
- [x] Bilingual docs (English and Indonesian)
- [x] Issue forms, PR template, code of conduct, security policy

## Next — v2.1

- [ ] Formal `data/schema.json` validation inside the CI job, not only as documentation
- [x] CSV and Markdown export per section for spreadsheets
- [ ] Prompt templates for mobile and desktop products

## Next — v2.2

- [ ] English item text alongside Indonesian (`data/checklist.en.json`), item for item
- [ ] Interactive audit script: answer Have or Missing per item, generate a Markdown report
- [ ] Section scores computed and written into `context/integra-context.md`
- [ ] Static site generated from `data/checklist.json`, no backend

## Maybe — v3

- [ ] Items grouped by role: founder, PM, engineer, designer
- [ ] Dependency-aware priority across sections, not just inside each one
- [ ] Small npm package exposing the data for other tooling

## Out of scope

- A running app or SaaS to manage the checklist
- Auth, database, or any backend
- Third-party dependencies in this repo

## Proposing a change

Open an issue labelled `roadmap`. Include the reason, who it helps, and how small the change is. Anything that adds a dependency gets declined.
