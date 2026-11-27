# Glossary

Bahasa Indonesia: [`docs/glossary.md`](../i18n/id/docs/glossary.md)

Terms used across the checklist. Definitions are short on purpose.

## Core ideas

| Term | Meaning |
|---|---|
| Item | One feature, written as one line. The unit of the checklist. |
| Have | Status for an item that exists in the running product and works when used. Requires proof. |
| Missing | Status for an item that is absent, half-built, or broken. The default status. |
| Order | A ranked list of Missing items inside one section, number 1 first. |
| Section | One of six groups of items. Sections are fixed at six. |
| Score | `Have ÷ items` for one section. Never summed across sections. |

## Product areas

| Term | Meaning |
|---|---|
| Shell | The persistent frame around content: header, nav, search, notifications, footer. |
| Landing | The public marketing surface: hero, proof, pricing, comparison, FAQ. |
| Onboarding | Everything between signup and the first useful action: wizard, email flow, empty states. |
| Dashboard | The signed-in product surface: navigation, tables, filters, charts, settings. |
| Developer-facing | What integrators need: API keys, reference, playground, webhooks, status page, SDKs. |
| Cross-cutting | Concerns that span every section: accessibility, security, performance, SEO, legal, observability. |

## Technical terms

| Term | Meaning |
|---|---|
| Command palette | Keyboard-first search and action launcher, usually ⌘K or Ctrl+K. |
| Breadcrumb | Path of the current page inside the hierarchy, with clickable ancestors. |
| Drawer | Panel that slides over content, used for navigation or detail views on mobile. |
| Empty state | What a surface shows before any data exists, including the action that creates data. |
| Skeleton | Placeholder shapes shown while content loads, sized like the real content. |
| Toast | Transient message confirming an action, distinct from an inline error. |
| Rate limit | A capped number of requests per time window, with headers telling the client when to retry. |
| Idempotency key | Client-generated value that makes a repeated request safe to retry without duplicate side effects. |
| Webhook | Server-to-server callback fired when an event happens. |
| SSE | Server-Sent Events: one long HTTP connection streaming updates from server to browser. |
| OpenAPI | Machine-readable description of an API: endpoints, parameters, responses. |
| Playground | Interactive page for calling the API from the browser without writing code. |
| Workspace | Container that groups members, projects and settings for one team or organisation. |
| Audit log | Chronological record of who did what and when, used for investigation and compliance. |
| CORS | Browser rule controlling which origins may call an API from a different domain. |
| CSP | Content Security Policy: rules limiting which sources a page may load. |
| SLA | Service Level Agreement: written commitment on uptime or support response time. |
| DPA | Data Processing Agreement: how personal data is processed, stored and protected. |
| PWA | Progressive Web App: installable web app that works offline. |
| WCAG | Web Content Accessibility Guidelines. The checklist targets AA. |
| Reduced motion | Browser preference that asks for animations to be removed or shortened. |
| Churn | Share of users who stop using the product in a given period. |
