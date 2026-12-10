# Security

Bahasa Indonesia: [`SECURITY.md`](i18n/id/SECURITY.md)

## Risk surface

This repo holds documents and standard-library Python scripts. No running application, no third-party dependencies, no credentials.

What still matters:

- **Scripts** — `scripts/audit.py`, `validate.py`, `build_context.py`, `export.py` run on contributor machines and in CI.
- **`.github/workflows/`** — runs shell commands with repo access.
- **External links** — references in documentation.

## Reporting

For findings with real impact (a workflow someone else can re-trigger, a script writing outside the repo, a supply-chain issue):

1. Use [private vulnerability reporting](https://github.com/adiprmx/integra/security/advisories/new), or
2. Contact the maintainer through the profile at [@adiprmx](https://github.com/adiprmx).

Do not open a public issue for an unfixed finding.

Include: reproduction steps, commit hash, observed impact, and a suggested fix if you have one.

## What to expect

| Stage | Target |
|---|---|
| Report acknowledged | 3 working days |
| Initial assessment | 7 working days |
| Fix or mitigation | 30 days for high impact |
| Credit | Under your name, on request |

## Out of scope

- Checklist content errors (wrong item, typo) — that is a normal issue.
- Bugs in GitHub itself.
- Social engineering against the maintainer.

## Supported versions

Only `main`. This repo does not maintain release branches.
