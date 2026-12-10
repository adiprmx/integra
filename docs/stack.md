# Stack — where every layer lives

Bahasa Indonesia: [`docs/stack.md`](../i18n/id/docs/stack.md)

Integra says **what** a complete product needs. This page says **where each
layer lives** when you build it — distilled from the owner's deep research
into modern full-stack needs: the
[fullstack-needs](https://github.com/adiprmx/fullstack-needs) repo
(13 sections, 43 topics, 160 needs, 1,000 provider entries with free tiers
and verdicts). Go there for the full hunt; use this page to decide fast.

## The rules that outrank any provider

1. **Quota is measured before load is placed.** Read the free tier's real
   ceiling, model your expected load against it, write both down. Hitting
   a limit first and thinking later is a failure, not a surprise.
2. **Every critical lane has a backup lane from day one** — a second
   provider, a cached snapshot, a degraded mode. Combo, mix, rotate.
3. **Never weld the engine to one host.** Standard protocols (SQL, S3,
   SMTP, HTTP) so any layer can move in an afternoon.
4. **Free-forever beats free-trial.** A layer that starts charging or
   expires is a debt with a date on it.
5. **Diagnosis comes from the official error code**, never from guessing.

## Layer by layer

| Layer | Decide | Free-forever starting points* |
|---|---|---|
| Frontend hosting + CDN | SSG/SSR/SPA per page type | Cloudflare Pages, Vercel, Netlify, GitHub Pages |
| Edge / serverless compute | request limits, cold start, CPU time | Cloudflare Workers, Deno Deploy, Vercel Functions |
| Backend runtime | always-on vs scale-to-zero, sleep behaviour | Render, Fly.io, Hugging Face Spaces, a small VPS |
| Database | SQL vs document vs KV; branching; backups | Supabase, Neon, Turso, PlanetScale-class, MongoDB Atlas |
| KV / cache | read/write quota per day — measure it | Cloudflare KV, Upstash Redis |
| Object / cloud storage | egress fees first, storage second | Cloudflare R2, Backblaze B2, Supabase Storage |
| Auth | Google/GitHub login, passkey, email OTP | Supabase Auth, Clerk-class, own sessions on your DB |
| Realtime | websockets vs SSE; connection ceilings | Supabase Realtime, Pusher-class, own SSE |
| Queue / jobs / cron | retries, dead-letter, schedule limits | Cloudflare Queues/Cron, Upstash QStash, GitHub Actions (manual) |
| Email | deliverability: SPF, DKIM, DMARC | Brevo, Resend, Mailjet |
| Payments (Indonesia) | QRIS, virtual account, e-wallet | Midtrans, Xendit, DOKU-class |
| Search | typo tolerance, index size | Meilisearch self-host, Algolia-class, Postgres FTS |
| AI / LLM | model routing, token budget, fallback | OpenRouter-class gateways, Groq, own key pool |
| Egress / IP / proxy | whose IP your traffic leaves from; rate limits per IP; a relay lane when the host's egress is narrow or blocked | Cloudflare Workers as relay, Tailscale, a cheap VPS exit |
| DNS / domain | anycast, DNSSEC, records as code | Cloudflare DNS |
| Observability | logs, traces, alerts, uptime | Sentry-class, UptimeRobot, PostHog |
| Analytics | privacy-respecting, no cookie banner debt | Plausible-class, Umami self-host, PostHog |

\* Starting points, not endorsements. Verify the current free tier on the
provider's own page before you build on it — quotas change, and rule 1
applies to this table too.

## Egress, IP, proxy — the layer everyone forgets

Your app also makes **outgoing** requests: APIs, webhooks, scraping your own
data sources, sending mail. That traffic leaves from some IP, through some
egress lane, with its own rate limits and reputation. Decide it on purpose:

- Which IP do third parties see, and is it shared with abusers?
- What happens when that lane is rate-limited or blocked — what is the
  second lane, and how does traffic fail over?
- Are secrets and tokens scoped per lane, so one blocked lane cannot take
  the product down with it?

## How this plugs into the checklist

When an agent builds from Integra, it states its stack as a table — one row
per layer above that the product actually needs, provider, quota ceiling,
expected load, backup lane — **before** writing code. A layer with no row
is a layer nobody decided. That is how "full-stack modern" stays real
instead of becoming a landing page with a database-shaped hole behind it.
