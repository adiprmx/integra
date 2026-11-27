# Prompt templates

Bahasa Indonesia: [`docs/prompt-templates.md`](../i18n/id/docs/prompt-templates.md)

Paste-ready prompts. Replace whatever sits inside `<angle brackets>`. Every example assumes the model can fetch a URL.

## 0. Base context — paste at the start of every session

```text
You are building <product name>: <one sentence on what it is>.
Target user: <who>. Stage: <prototype / beta / production>.

Read this project context first:
https://raw.githubusercontent.com/adiprmx/integra/main/context/integra-context.md

Rules:
- Work only on the section relevant to the task below.
- Do not add features outside the checklist without asking.
- If a requested item is not in the checklist, say "not in checklist" and
  propose it. Never add it silently.
- Cite the section number (01-06) whenever you reference an item.
```

## 1. Build a landing page (section 02)

```text
Read https://raw.githubusercontent.com/adiprmx/integra/main/checklist/02-landing-marketing.md

Build the landing page for <product> (<target user>, <main value>).
Start with Missing items, in the section's Order, beginning at number 1.
For every item you implement:
1. name the item and its order number,
2. write the component code,
3. state how the item can be proven to work.
Skip items already marked Have.
```

## 2. Build onboarding (section 03)

```text
Read https://raw.githubusercontent.com/adiprmx/integra/main/checklist/03-onboarding.md

Design onboarding for <product> from signup to first value (time-to-value).
Include the wizard, the email flow, and the first empty state.
Every step must cite an item from section 03 by name.
Mark each step as frontend-only or requiring backend work.
```

## 3. Build the dashboard (section 04)

```text
Read https://raw.githubusercontent.com/adiprmx/integra/main/checklist/04-dashboard-aplikasi.md

Build the dashboard for <product>, following section 04's Order from number 1.
For each screen, specify: data required, endpoint called, empty state,
error state, and loading state.
Do not invent endpoints. If one is missing, write "endpoint does not exist yet".
```

## 4. Build developer-facing pages (section 05)

```text
Read https://raw.githubusercontent.com/adiprmx/integra/main/checklist/05-developer-facing.md

Build the developer surface: API keys, per-endpoint examples, playground,
webhooks, and status page. Every item must cite an item from section 05.
If the API contract does not exist, write the minimal contract first
(endpoint, method, parameters, sample response) before any UI.
```

## 5. Audit a product — required output format

```text
Read https://raw.githubusercontent.com/adiprmx/integra/main/checklist/<number>-<section>.md

Audit <product> for section <number>. For each item decide:
- Have: it exists and works.
- Missing: it is absent, or present but broken.

Never mark Have without proof (screenshot, code, or observed behaviour).

Answer exactly in this format:
Section: <number> <section name>
Have: <count>
Missing: <count>
Order:
1. <item name>
2. <item name>
```

## 6. Judge release readiness

```text
Read https://raw.githubusercontent.com/adiprmx/integra/main/context/integra-context.md

Assess whether <product> is ready to launch. Score each section
(Have ÷ items). Do not sum the sections into a single number.

Then answer three things:
1. Which section is the biggest risk if launched today, and why.
2. The three items that must be fixed first, with section numbers.
3. Which items can be deferred, and why.
```

## 7. Keep several agents consistent

When more than one model works on the same product, paste this in every session so their answers do not drift:

```text
The source of truth for this project is the integra repo at <version or commit>.
Do not change the item list, do not add a section.
If you need an item that does not exist, list it at the end of your answer
under "proposed new items". Do not treat it as existing.
```
