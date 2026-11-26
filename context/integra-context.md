# Integra — konteks proyek

File ini dihasilkan otomatis oleh `scripts/build_context.py` dari `data/checklist.json`.
Jangan diedit manual. Repo: https://github.com/adiprmx/integra

## Apa ini

Konteks proyek dan checklist kelengkapan untuk membangun website dan aplikasi.
Dibuat supaya AI agent dan manusia memakai pemahaman yang sama tentang apa yang
dibangun, untuk siapa, dan apa yang masih kurang.

## Aturan pemakaian

1. Kerjakan hanya bagian yang relevan dengan tugas. Jangan mulai dari semua item.
2. Jangan menambah item di luar daftar ini tanpa bertanya. Kalau butuh, tulis sebagai usulan.
3. Status `Punya` hanya untuk item yang terbukti ada dan berfungsi. Ragu = `Belum`.
4. Satu item, satu status. Item `Punya` tidak masuk urutan.
5. Selalu sebut nomor bagian (01–06) saat merujuk item.
6. Skor dihitung per bagian: jumlah `Punya` dibagi jumlah item bagian itu.
   Jangan menggabungkan skor semua bagian menjadi satu angka.

## Ringkasan

Total: **1006 item** — 35 Punya, 943 Belum.

| Bagian | Item | Punya | Belum |
|---|--:|--:|--:|
| 01-shell-global | 125 | 6 | 111 |
| 02-landing-marketing | 160 | 13 | 147 |
| 03-onboarding | 156 | 1 | 146 |
| 04-dashboard-aplikasi | 211 | 5 | 200 |
| 05-developer-facing | 164 | 5 | 155 |
| 06-lintas-potong | 190 | 5 | 184 |
| **Total** | **1006** | **35** | **943** |

## Isi


## 01-shell-global

Shell global

Item: 125 — Punya 6, Belum 111.

### Item

- Header sticky
- logo/mark
- nav utama
- mega-menu
- mobile drawer
- breadcrumb
- breadcrumb dropdown
- command palette (⌘K)
- command palette actions
- global search
- search results page
- search filters
- recent searches
- theme toggle
- theme system/light/dark
- locale switcher
- locale persistence
- notification bell
- notification center
- notification filters
- mark all read
- notification email digest
- notification push
- notification webhook
- user menu
- avatar
- workspace switcher (header)
- switch account
- status pill
- status pill klik ke detail
- environment badge sandbox/live
- announcement bar
- announcement archive
- announcement dismiss
- announcement multiple/priority
- cookie/consent banner
- cookie preferences center
- footer (sitemap, newsletter, sosial, legal)
- footer status link
- footer changelog link
- footer docs link
- footer language selector
- footer link to Accessibility Statement
- footer cookie policy
- footer security
- footer DPA
- footer careers
- footer press
- footer blog
- footer community
- footer GitHub/X/Discord/YouTube/LinkedIn
- skip-link
- skip-link to main/search/footer
- back-to-top
- help / shortcut keyboard
- docs version switcher
- footer help center link
- changelog link
- GitHub link
- community link
- global loading bar
- toast container
- offline banner
- maintenance banner
- browser tab title dynamic
- favicon status dot
- 404 & 500 page
- 404 search + suggested links + report broken link
- 500 retry + status link + error ID/request ID
- 403, 429 & maintenance page
- 429 retry-after countdown
- maintenance ETA
- offline page + retry
- print styles
- focus trap drawer/palette/modal
- keyboard navigation
- screen reader live region
- reduced motion (shell)
- PWA install prompt
- favicon/manifest
- recently visited pages (command palette)
- quick actions create key/webhook (command palette)
- admin impersonation / view as user
- AI assistant button in header (copilot)
- mobile app deep link banner (open in app)
- workspace recent list in switcher (header)
- command palette recent commands history
- shell keyboard shortcuts cheat sheet page
- notification snooze / mute per event type
- notification digest frequency settings (daily/weekly)
- header search input in header
- header breadcrumbs mobile collapse
- header workspace avatar
- header environment switcher dropdown
- header status history tooltip
- command palette fuzzy search
- command palette recent files
- command palette keyboard hint footer
- command palette theme quick switch
- command palette create workspace action
- global search autocomplete suggestions
- global search search by ID
- global search filters by date
- global search saved searches
- notification bell unread count badge
- notification center mark as unread
- notification center delete notification
- notification center filter by workspace
- notification settings per workspace
- user menu profile link
- user menu settings link
- user menu billing link
- user menu logout all sessions link
- avatar upload in header menu
- avatar initials fallback
- theme toggle system auto by OS
- theme toggle per workspace
- locale switcher flag icons
- locale switcher auto-detect
- announcement bar CTA button
- announcement bar close per user
- cookie banner accept all / reject all / customize
- cookie banner re-open from footer
- footer newsletter subscribe inline
- footer social share buttons

### Urutan pengerjaan

1. ** 1. breadcrumb + drawer + mega-menu
2. notification center + user menu
3. 404/500/403/429/maintenance/offline kustom
4. locale + consent + cookie preferences
5. status pill klik + announcement archive
6. search results + help/shortcut + docs version switcher

## 02-landing-marketing

Landing / marketing

Item: 160 — Punya 13, Belum 147.

### Item

- Hero (split · centered · product-shot · video)
- hero personalization
- demo interaktif tanpa daftar
- eyebrow
- eyebrow badge New/v2.0
- subhead
- subhead dynamic live numbers
- CTA primer+sekunder
- CTA demo booking
- CTA tertiary text link
- CTA email capture
- sticky CTA mobile
- social proof (logo klien, testimoni, rating)
- G2/Capterra rating
- Product Hunt badge
- testimoni teks
- testimoni video
- testimoni carousel/grid
- verified badge
- case study
- customer story
- feature grid (bento · tabbed · alternating)
- feature icons/illustrations/interactive
- screenshot produk
- screenshot light/dark annotated zoom
- video demo
- product tour
- sampel kode
- code copy button
- code live run
- integrasi/logo rail
- halaman integrasi detail
- integrasi search/filter/category
- integrasi setup steps
- OAuth connect
- halaman per-endpoint
- halaman per-use-case
- halaman per-persona
- halaman per-industri
- stat band
- stat animated counters source
- comparison table
- comparison vs kompetitor
- comparison vs build sendiri
- comparison migration effort
- pricing (tiered, toggle bulanan/tahunan, feature matrix, FAQ)
- FAQ pricing
- pricing free limits detailed
- enterprise custom pricing
- contact sales
- discount annual
- student/nonprofit
- currency selector
- tax inclusive
- trial
- money-back guarantee
- kalkulator limit/kuota/biaya
- ROI calculator
- kalkulator usage slider endpoint mix overage
- use-case cards
- use-case by industry/role/company size
- how-it-works 3 langkah
- how-it-works video/code
- timeline/roadmap
- timeline product history milestones
- roadmap publik + voting
- roadmap status planned/in progress/done comments
- changelog teaser
- changelog RSS
- changelog filter by type
- changelog email subscribe
- blog cards
- blog search/filter/tag
- blog authors
- related posts
- newsletter
- newsletter archive
- team
- team photos roles social hiring
- careers
- careers open positions benefits culture application
- press kit
- brand assets
- media kit
- brand guidelines colors fonts
- FAQ accordion
- FAQ search categories
- FAQ schema SEO
- FAQ contact support
- CTA band penutup
- CTA no credit card note
- security/compliance
- trust center
- SLA promise
- uptime badge live
- security encryption data residency
- open source
- community Discord/GitHub
- forum
- webinar/event
- guide/ebook download
- migration guide (landing)
- docs teaser
- API status embed
- awards
- press logos
- partner logos
- social share
- OG per landing
- localized landing
- programmatic SEO landing
- App Store / Google Play badges
- free tool / lead magnet
- pricing auto-detect local currency
- integration marketplace
- AI features section (copilot demo)
- customer logos by use-case with quotes
- savings vs competitor calculator
- public beta / early access signup
- press / media coverage logos + quotes
- landing page A/B test variants
- landing personalization by referrer / campaign
- Zapier / Make / n8n integration logos
- Slack app / Discord bot / Telegram bot listings
- ambassador program page
- hero video autoplay muted
- hero video captions / transcript
- hero CTA scroll to pricing
- hero trust logos row
- hero free trial badge
- feature grid icons custom
- feature grid video per feature
- feature comparison mini table
- screenshot carousel
- screenshot before/after slider
- demo video chapters
- demo video transcript
- pricing toggle monthly/yearly save %
- pricing per-seat calculator
- pricing enterprise quote form
- pricing FAQ per tier
- FAQ category icons
- FAQ last updated date
- blog featured post
- blog reading time
- blog share buttons
- changelog version numbers
- changelog breaking change labels
- roadmap public comments voting per item
- roadmap ETA dates
- testimonial company logo + role + photo
- testimonial star rating per review
- case study metrics (numbers)
- case study PDF download
- integration logo search by name
- integration category API / auth / storage
- integration setup video
- use-case template gallery
- use-case starter code
- social proof live signup counter

### Urutan pengerjaan

1. ** 1. pricing + comparison + FAQ
2. demo interaktif + screenshot produk
3. social proof + testimoni + case study
4. halaman per-endpoint + kalkulator
5. use-case + blog/changelog + roadmap voting
6. security/compliance + trust center + komunitas

## 03-onboarding

Onboarding

Item: 156 — Punya 1, Belum 146.

### Item

- Signup/login (email, OAuth, magic link, passkey)
- SSO/SAML
- signup email validation live
- terms checkbox
- captcha/Turnstile
- honeypot
- login remember me
- login device trust
- suspicious login alert
- verifikasi email
- resend verifikasi
- verifikasi expiry
- verifikasi change email
- reset password
- forgot password
- reset token expiry
- password strength
- breached password check
- MFA
- MFA TOTP
- MFA SMS
- authenticator app
- backup codes
- recovery codes
- MFA setup wizard QR code
- backup codes download/print
- setup profil
- avatar upload
- nama/display name
- company
- role
- use case
- bio
- timezone
- bahasa preferensi
- buat workspace/org
- rename workspace
- workspace slug
- workspace logo
- delete workspace
- transfer workspace
- undang anggota
- invite link
- invite expiry
- invite bulk
- pending invites
- resend invite
- revoke invite
- pilih role
- role custom
- permissions matrix
- pilih plan/trial
- plan comparison in onboarding
- trial countdown
- trial expiry
- trial end reminders
- trial convert
- upgrade/downgrade trial
- buat API key pertama
- key scopes (onboarding)
- key naming
- key copy/download/show once
- key expiry (onboarding)
- key test call
- wizard quickstart
- wizard steps progress bar
- wizard validation back/next save draft
- tab bahasa (curl/js/python)
- tab bahasa (go/php/ruby)
- tab bahasa (Java/.NET)
- sandbox interaktif
- sandbox prefilled examples run share history
- progress checklist
- progress checklist persistent
- progress checklist dismiss celebrate reward
- coach mark/tooltip
- tour interaktif
- spotlight
- skip tour
- restart tour
- empty state (onboarding)
- seeded demo workspace
- demo key
- sample data
- demo data reset
- activation event (first API call sukses)
- activation webhook test
- dashboard tour
- celebration
- "skip for now"
- skip resume later reminder
- email drip
- welcome email
- onboarding checklist email
- email drip day 0/1/3/7/14
- email unsubscribe
- in-app guide
- help widget
- delete account
- export data (akun)
- data deletion request
- account deactivation
- session management
- device list
- logout all devices
- signup Apple (OAuth Apple)
- OTP phone signup
- email verification 6-digit code
- username/handle unique
- import data / existing API keys
- onboarding survey after activation
- biometric login setup (Face ID / fingerprint)
- connect calendar / Slack during onboarding
- team onboarding checklist per role
- data import wizard (CSV / JSON / from competitor)
- activation milestone rewards / badges
- onboarding video tutorial
- onboarding live demo booking (1:1)
- onboarding concierge for enterprise
- onboarding email in local language
- account merge (link multiple OAuth accounts)
- signup form password show/hide
- signup form email domain check
- signup form company size select
- signup form referral source select
- login with SSO button list
- login with magic link resend timer
- login captcha after 3 failed attempts
- password reset via email code
- password reset via SMS code
- MFA backup via email code
- MFA remember this device 30 days
- profile avatar crop tool
- profile display name uniqueness check
- profile pronouns field
- profile job title field
- profile company website field
- workspace invite via email CSV upload
- workspace invite via Slack import
- workspace role viewer / editor / admin descriptions
- workspace billing owner transfer
- plan trial 14 days no card
- plan trial extension request
- plan usage limit warning in onboarding
- API key first call test result display
- API key copy button with feedback
- API key QR code for mobile
- wizard step skip with reason
- wizard progress saved across devices
- wizard help video per step
- sandbox example in Python
- sandbox example in JavaScript
- sandbox example in cURL
- sandbox run history export
- sandbox share via link with expiry
- onboarding completion certificate / badge

### Urutan pengerjaan

1. ** 1. akun/auth + verifikasi + reset + MFA
2. workspace + invite + role
3. plan/trial + API key pertama
4. wizard berprogress + seeded demo + activation
5. email flow + delete/export + session/device

## 04-dashboard-aplikasi

Dashboard aplikasi

Item: 211 — Punya 5, Belum 200.

### Item

- App shell (sidebar, collapse, active marker, mobile trigger)
- mobile bottom nav
- sidebar favorites/pinned
- sidebar recent
- sidebar search
- sidebar sections collapsible groups
- workspace switcher (dashboard)
- workspace create/search/recent/logo
- overview (KPI cards, chart, sparkline, activity feed, health)
- chart types line/bar/area
- date compare
- export chart
- drill down
- usage per-endpoint
- usage per-key
- usage per-user
- usage per-workspace
- usage per-region
- usage per-status code
- usage per-error
- usage per-hari/minggu/bulan
- alert kuota 80%/100%
- alert error spike
- alert latency spike
- alert downtime
- alert webhook failure
- alert billing
- alert security login
- alert channels email/in-app/webhook/Slack/Telegram/SMS
- cost projection
- overage warning
- data table toolkit (sort, filter, paginate, bulk select, column config, export CSV)
- export JSON
- search
- sort multi
- filter advanced
- paginate cursor/offset
- bulk actions delete/export
- column config save
- row expand
- inline edit
- detail drawer
- detail drawer tabs history related actions
- form create/edit (validasi inline, autosave, dirty guard)
- form draft
- autosave conflict
- settings (profil, keamanan, billing, API key, webhook, anggota, role, audit log, danger zone)
- settings notifications preferences
- settings appearance
- settings language
- settings timezone
- settings data export
- key scopes (dashboard)
- last used + last IP
- rotate key
- revoke key
- grace period delete
- key expiry (dashboard)
- key IP allowlist per key
- key usage
- key restore grace
- billing (invoice, ganti kartu, ubah plan, meter pemakaian, warning kuota)
- invoice PDF
- tax/VAT
- payment history
- payment methods list/add/remove/default
- card expiry warning
- refund
- cancel plan
- cancel survey
- prorate
- credits
- coupons
- tax ID
- billing address
- billing email
- usage-based billing
- overage billing
- dunning failed payment retry grace
- usage & analytics (rate-limit, spend, p95 chart)
- p99 chart
- latency by region (dashboard analytics)
- error rate
- success rate
- error breakdown
- top endpoints/keys/IPs
- geographic
- time range picker + timezone
- time range presets custom
- compare previous
- UTC/local
- date format
- log/request inspector + replay
- redact secret otomatis
- PII masking
- timing waterfall
- share log link
- search filter logs
- filter by status/method/endpoint/key/IP
- saved filters
- log retention
- export logs
- status & incident
- incident history
- incident detail
- subscribe status (dashboard)
- changelog
- changelog in-app filter mark read
- support/tiket
- support tickets list priority attachments status reply close reopen
- support SLA (dashboard)
- response time
- satisfaction rating
- knowledge base search
- feedback widget
- feedback screenshot vote roadmap link
- feature request
- keyboard shortcuts
- keyboard shortcuts custom
- saved views
- saved views share default
- onboarding checklist
- onboarding checklist in dashboard
- toast
- toast action button history
- modal konfirmasi
- modal type-to-confirm destructive
- undo
- undo delete key/workspace/member toast undo 10s
- skeleton
- skeleton per card
- skeleton per table
- skeleton per chart
- error boundary
- error boundary per widget
- error retry
- report error
- error ID (dashboard)
- state offline
- offline queue actions retry sync
- optimistic UI
- optimistic rollback on error
- empty state per section
- loading state
- error state
- partial state
- mobile responsive tables to cards
- notifications in-app
- activity log
- audit export
- team invite
- remove member
- transfer ownership
- SSO enforcement
- IP allowlist (dashboard)
- session revoke
- 2FA enforcement
- API key usage chart
- webhook delivery log (dashboard)
- dashboard widgets drag-drop / rearrange
- scheduled reports weekly (email/PDF)
- bulk import members/keys via CSV
- usage anomaly detection
- in-app product updates feed
- real-time collaboration (presence, comments, mentions)
- version history / restore for settings & keys
- custom branding / white label (logo, colors, custom domain)
- SCIM user provisioning
- AI usage insights (recommendations, cost optimization)
- scheduled export to Google Drive / S3 / email
- dashboard share link (public / private, expiry)
- dashboard export PDF
- dashboard time zone per user
- dashboard dark mode per user
- support ticket SLA by plan
- support in multiple languages
- KPI card click to drill down
- KPI card date range selector
- KPI card export CSV per card
- chart zoom / pan
- chart tooltip detailed
- chart legend toggle
- chart download PNG
- usage table filter by date preset
- usage table search by key ID
- usage table export selected rows
- alert rule create custom threshold
- alert rule edit / delete
- alert history log
- alert mute for 1 hour / 1 day
- billing invoice download per month
- billing invoice email to finance
- billing payment method expiry reminder
- billing plan change preview (prorate preview)
- log inspector filter by response time
- log inspector filter by user agent
- log inspector copy as cURL
- log inspector download raw JSON
- webhook delivery retry with new payload
- webhook delivery filter by event
- webhook delivery export CSV
- support ticket attach screenshot
- support ticket priority change
- support ticket assign to agent
- support ticket internal notes
- saved view rename / delete
- saved view set as default for team
- settings audit log filter by user
- settings danger zone confirm with password
- team member last active date
- team member role change history

### Urutan pengerjaan

1. ** 1. sidebar shell + KPI/chart + usage
2. billing + invoice + alert kuota + dunning
3. log inspector + webhook delivery + redact
4. audit + anggota/role + saved views/export
5. toast + error boundary + offline/undo/optimistic

## 05-developer-facing

Developer-facing

Item: 164 — Punya 5, Belum 155.

### Item

- API key manager
- create/rename/delete key
- key prefix sk_/pk_
- key expiry (API)
- webhook + retry
- webhook create/edit/delete/test
- webhook retry manual
- webhook bulk retry
- webhook delivery log (developer)
- test event
- webhook delivery attempts
- webhook response body headers
- webhook signing secret rotate
- retry policy config
- endpoint URL validation
- SSL check
- event types catalog
- playground
- playground request builder
- playground headers body editor JSON params auth
- shareable playground link
- playground history
- saved requests
- collections
- environments sandbox/live
- playground share link embed
- playground import/export curl/Postman
- OpenAPI viewer
- OpenAPI download
- OpenAPI download JSON/YAML
- OpenAPI versioning
- OpenAPI search try
- OpenAPI changelog diff
- OpenAPI spec validation
- SDK snippet
- SDK resmi (JS/Python)
- SDK resmi (Go/PHP/Ruby)
- SDK install npm/pip
- SDK usage version changelog
- SDK GitHub repo issues stars
- Postman collection
- Insomnia collection
- Bruno
- codegen curl/js/python/go/php/ruby
- sandbox vs live key
- sandbox data isolation
- sandbox/live environment switcher banner
- mock server
- rate-limit visualizer
- rate-limit gauge
- per-endpoint rate limit
- global rate limit
- rate-limit per key per IP
- rate-limit headers explain
- rate-limit headers X-RateLimit
- retry-after
- burst
- quota reset countdown
- event stream overview
- event stream SSE
- event stream WebSocket
- event filter pause/resume reconnect export
- audit trail
- audit filter actor/action/date
- audit export CSV
- audit retention IP user agent
- changelog API
- changelog API endpoint RSS webhook for changelog
- error catalog
- error code search
- error HTTP status message cause fix example related docs
- versioning + deprecation policy
- versioning URL /v1 header version
- deprecation date sunset
- migration guide (API versioning)
- breaking changes list
- deprecation warnings header
- idempotency key
- idempotency TTL 24h replay conflict
- CORS policy
- CORS allowed origins preflight credentials docs
- pagination conventions
- pagination cursor offset limit max total count next/prev
- sorting/filtering conventions
- response envelope
- request validation
- auth methods Bearer/API key/query
- auth OAuth2 JWT scopes
- IP allowlist (API)
- key scopes (API)
- test keys
- example requests per endpoint
- response schema explorer
- try it live
- docs search
- docs versioning
- cookbook/recipes
- tutorials/video courses
- templates/starter kits
- troubleshooting guide
- FAQ developer
- community forum (developer)
- status per-endpoint
- latency per-endpoint
- uptime per-endpoint
- batch endpoints
- async jobs
- file upload limits
- timeout limits
- payload limits
- CLI tool
- GraphQL / gRPC endpoint
- Terraform / Pulumi provider
- SDK mobile Swift/Kotlin
- webhook signature verification example code
- OAuth2 PKCE flow
- API testing in CI / GitHub Action
- scheduled automatic key rotation
- AI code generation from OpenAPI
- AI error explanation (explain error + fix suggestion)
- API key scopes per endpoint (granular)
- webhook testing UI with replay
- API sandbox with fake / mock data per endpoint
- status page API + webhook for status changes
- API usage alerts per customer
- API version sunset notification email
- docs feedback (was this helpful) per page
- docs offline PDF export
- AI prompt history + AI usage limits
- OpenAPI spec download per version
- OpenAPI spec changelog per endpoint
- SDK version pinning
- SDK changelog per release
- SDK example app repo
- Postman collection environment variables
- Postman collection pre-request scripts
- codegen output TypeScript types
- codegen output OpenAPI client
- playground request save to collection
- playground response save as example
- playground environment variables
- playground auth token auto-refresh
- rate limit dashboard per key
- rate limit alert at 80%
- rate limit burst allowance display
- event stream filter by event type
- event stream pause / resume button
- event stream export to file
- error catalog error code 400 list
- error catalog error code 401 list
- error catalog error code 429 list
- error catalog error code 500 list
- versioning deprecation email per user
- versioning migration checklist
- idempotency key auto-generate
- idempotency key replay response
- CORS preflight test tool
- pagination example with next token
- sorting example asc / desc
- auth OAuth2 refresh token flow
- auth API key rotation via API
- test keys with fake data
- test keys expiry 7 days
- community forum search by tag

### Urutan pengerjaan

1. ** 1. webhook + delivery log + test/replay
2. error catalog + versioning/deprecation
3. SDK + Postman + codegen + shareable playground
4. sandbox/live terpisah + mock server + idempotency
5. audit + event types + per-endpoint rate limit/status

## 06-lintas-potong

Lintas-potong (sering dilupakan)

Item: 190 — Punya 5, Belum 184.

### Item

- Design system (token, skala tipe, spacing, motion)
- color
- radius
- shadow
- components library
- Storybook
- Figma
- icons
- illustrations
- empty states (design system)
- semua state (empty/loading/error/partial)
- success state
- disabled state
- skeleton state
- a11y (fokus, kontras, keyboard, screen reader)
- focus visible
- contrast AAA
- alt text
- aria labels
- reduced motion (a11y)
- font size
- color blind safe
- performa (SSR/ISR/streaming, code splitting, image opt)
- font opt
- bundle size budget
- Lighthouse score
- Core Web Vitals
- CDN
- caching
- lazy load
- prefetch
- service worker
- SEO (meta, OG, sitemap, robots, structured data)
- Twitter card
- sitemap index
- canonical
- OG image per halaman
- sitemap docs/tools
- hreflang
- analytics
- product analytics funnel
- retention
- privacy
- cookieless
- opt-out
- docs search analytics
- error monitoring
- log monitoring
- release tracking
- user feedback on error
- error ID (monitoring)
- i18n
- i18n RTL
- translation missing fallback
- language detection
- date/time/number/currency formatting
- responsif
- mobile 360
- tablet
- desktop
- ultrawide
- touch targets 44px
- bottom nav
- keamanan (CSRF, CSP, rate limit, sesi)
- HSTS
- X-Frame
- password hashing
- session expiry
- brute force protection
- secret scanning
- dependency scanning
- pen test
- vulnerability disclosure
- security headers test
- backup/restore
- DB backup
- restore test
- PITR
- export data (GDPR)
- disaster recovery
- RTO/RPO
- multi-region
- multi-region failover
- latency by region (infra)
- PWA/offline docs
- PWA push notifications
- help center
- help search
- help articles categories
- feedback helpful/not
- contact
- community
- Terms of Service
- Privacy Policy
- Cookie Policy
- SLA/uptime guarantee
- Fair Use / Abuse Policy
- Acceptable Use
- Security Policy
- Accessibility Statement document
- security.txt
- responsible disclosure
- bug bounty
- data retention
- GDPR data deletion
- DPA
- subprocessors
- compliance SOC2/GDPR/ISO
- status history 90 hari
- subscribe status (email/webhook/SMS)
- incident postmortem
- maintenance window
- deprecation notices
- release notes
- public roadmap
- feedback board
- feature voting
- comments
- support SLA (lintas-potong)
- uptime SLA
- support live chat
- support email
- office hours
- community forum (support)
- Discord
- referral program
- affiliate
- credits for referral
- invite friends
- enterprise contact sales
- enterprise custom plan
- enterprise SSO/SAML
- enterprise DPA
- enterprise security review
- enterprise procurement
- staging / preview environment
- feature flags + gradual rollout
- A/B testing
- browser support matrix
- DMCA / takedown policy
- data region selector (EU/US/Asia)
- incident communication templates
- WCAG 2.2 AA certification / VPAT document
- third-party licenses / open source attribution page
- age restriction / COPPA / minors policy
- export control / sanctions compliance
- data classification (PII / sensitive tagging)
- load / stress test results public
- beta program / early access channel + feedback
- privacy / terms / cookie policy version history
- consent log (who consented when)
- invoice language + tax exemption + purchase order / net terms
- credits expiry + annual prepay discount
- data anonymization tool
- community guidelines + moderation policy
- design token color palette page
- design token spacing scale page
- design token typography scale page
- component button variants
- component input variants
- component modal variants
- Storybook docs per component
- Figma component library link
- icon library search
- illustration library
- a11y keyboard focus order test
- a11y screen reader test report
- a11y color contrast checker tool
- performance bundle size per page
- performance image optimization report
- performance font loading display swap
- SEO meta title per page
- SEO meta description per page
- SEO robots.txt allow / disallow
- SEO sitemap lastmod dates
- analytics funnel step drop-off
- analytics retention cohort table
- analytics user journey map
- error monitoring release version tag
- error monitoring user impact count
- i18n translation progress per language
- i18n fallback language selector
- i18n date format per locale
- security CSP report-only mode
- security HSTS preload list
- security dependency update bot
- backup restore drill report
- backup encryption at rest
- disaster recovery runbook public
- help center article rating

### Urutan pengerjaan

1. ** 1. OG/sitemap/robots + structured data + canonical
2. CSP + keamanan + error monitoring + analytics
3. i18n + a11y + responsif
4. legal + SLA + security.txt + status history + postmortem
5. backup/restore + PWA + help center + roadmap/feedback + referral/enterprise


## Format laporan audit

```text
Bagian: <nomor> <nama bagian>
Punya: <jumlah>
Belum: <jumlah>
Urutan:
1. <nama item>
2. <nama item>
```

## Berkas terkait

- `AGENTS.md` — aturan kerja agent
- `data/checklist.json` — data mentah
- `checklist/*.md` — versi manusia per bagian
- `docs/prompt-templates.md` — prompt siap tempel
