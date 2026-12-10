# Support

Bahasa Indonesia: [`SUPPORT.md`](i18n/id/SUPPORT.md)

Most questions are answered by the docs. Check here before opening an issue.

## Docs

| You need | Read |
|---|---|
| How to run an audit | [`docs/how-to-use.md`](docs/how-to-use.md) |
| What a term means | [`docs/glossary.md`](docs/glossary.md) |
| Rules for AI agents | [`AGENTS.md`](AGENTS.md), [`docs/ai-instructions.md`](docs/ai-instructions.md) |
| Ready-to-paste prompts | [`docs/prompt-templates.md`](docs/prompt-templates.md) |
| How to contribute | [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| What changed | [`CHANGELOG.md`](CHANGELOG.md) |
| What is next | [`ROADMAP.md`](ROADMAP.md) |

## FAQ

**Is this an app or a library?**
No. Documents and three Python scripts. No build step, no dependencies, nothing to install.

**Can I use it commercially?**
Yes. MIT, no restrictions.

**Does it work for non-web products?**
The item set targets web products and SaaS dashboards. Cross-cutting items (security, legal, accessibility) apply to mobile and desktop too.

**Can I drop items I do not care about?**
In your own copy, yes. In this repo, items are not deleted. If an item is conceptually wrong, open an issue with the reason.

**Why is Have only 38 of 594?**
Because `Have` requires proof. A small honest number beats a large unverified one. Section status gets filled in when you audit a specific product.

**How does an AI use this repo?**
See [`docs/prompt-templates.md`](docs/prompt-templates.md). Short version: give the agent `context/integra-context.md`, or point it at `AGENTS.md`, then give the task.

**Why is the checklist content in Indonesian?**
That is where the project started. English docs and prompts are available; item translation is on the [roadmap](ROADMAP.md).

## Reporting problems

- Wrong item, duplicate, or spelling: issue form **Correction**.
- New item: issue form **New item**.
- Script or CI bug: issue form **Bug**.
- Security: do not open a public issue, follow [`SECURITY.md`](SECURITY.md).

## Response time

Issues get an answer in 3–7 working days. PRs that pass CI and only touch docs are usually faster.
