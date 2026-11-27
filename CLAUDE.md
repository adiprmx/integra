# CLAUDE.md

Read [AGENTS.md](AGENTS.md) before changing anything here.

Short version:

- Source of truth: `data/checklist.json`, then `checklist/*.md`. If they disagree, the JSON wins.
- 1006 items, six sections, fixed. Never add a seventh section.
- `Have` requires proof that the item works in the running product. Everything else is `Missing`.
- Never invent items. Propose them in an issue instead.
- One pull request, one topic. Change the JSON and the matching Markdown together.

Full context for a task, one file: <https://raw.githubusercontent.com/adiprmx/integra/main/llms-full.txt>
