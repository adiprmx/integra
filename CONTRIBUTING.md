# Contributing

Bahasa Indonesia: [`CONTRIBUTING.md`](i18n/id/CONTRIBUTING.md)

Thanks for looking. This repo grows from small corrections: one clearer item, one duplicate removed, one spelling aligned between two files. All of it counts.

Read [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) first.

## What to work on

| Kind of work | Label | Fits |
|---|---|---|
| Typos, spelling, terminology | `good first issue` | First-time contributor |
| Duplicate items across sections | `good first issue` | First-time contributor |
| New item in an existing section | `enhancement` | Someone who knows the product area |
| Docs or script fixes | `documentation`, `tooling` | Developers |
| Validator or CI bugs | `bug` | Developers |

There is no seventh section. Ever.

## Item rules

1. **One line, one item.** One concept per item. Do not merge two features.
2. **Check for duplicates in two places** — `data/checklist.json` and `checklist/*.md`. Search exact spelling and near matches (`user menu` vs `user navigation`).
3. **Do not add what already exists**, including the same concept in another section with identical context.
4. **Match the spelling style** of neighbouring items: lowercase, technical terms kept in English.
5. **JSON and Markdown must be character-for-character identical** for the same item.

Good:

```text
webhook delivery log
```

Rejected:

```text
Webhook log and manual retry UI at once
```

Reason: two concepts, capitalised start, blurred scope.

## Pull request flow

```bash
# 1. fork, then clone
git clone https://github.com/<you>/integra && cd integra

# 2. branch from main
git checkout -b fix/duplicate-breadcrumb-section-01

# 3. edit both places
#    checklist/*.md  AND  data/checklist.json

# 4. verify before pushing
python3 scripts/validate.py

# 5. if you touched data/checklist.json, regenerate the context file
python3 scripts/build_context.py

# 6. commit and push
git commit -am "fix: remove duplicate breadcrumb item in section 01"
git push origin fix/duplicate-breadcrumb-section-01
```

Then open the pull request against `main`. One topic per PR.

## Commit format

Conventional Commits, English or Indonesian either is fine:

```text
feat: add webhook bulk retry item to section 05
fix: align command palette spelling between JSON and Markdown
docs: clarify section scoring in how-to-use
chore: bump validate workflow
```

## What CI checks

`python3 scripts/validate.py` runs on every pull request. These fail the build:

- Invalid JSON, or the section structure changed.
- Item, Have, or Missing counts differ from the README table.
- Duplicate items inside one section.
- A `checklist/*.md` file missing, or the section count is not six.

These only warn, and do not fail:

- A Have or Missing entry that does not match an item's exact text (the data uses shorter labels for some entries).
- Leftover `**` markers inside Have or Missing entries.

Warnings are work, not noise. Fixing user-visible ones is welcome.

## Review

- One maintainer approval is enough for documentation.
- Data changes need two things: passing validator and a clear reason.
- When in doubt, the maintainer decides by two rules: one concept is one item, and `Have` needs proof.

## Licensing your contribution

By submitting a contribution you agree it is licensed under [MIT](LICENSE).
