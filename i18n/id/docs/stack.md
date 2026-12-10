# Stack — tiap lapisan tinggal di mana

English: [`docs/stack.md`](../../../docs/stack.md)

Integra menyebut **apa** yang dibutuhkan produk yang lengkap. Halaman ini
menyebut **di mana tiap lapisan tinggal** saat dibangun — disuling dari
deep research pemilik tentang kebutuhan full-stack modern: repo
[fullstack-needs](https://github.com/adiprmx/fullstack-needs)
(13 bagian, 43 topik, 160 kebutuhan, 1.000 entri provider dengan free tier
dan vonisnya). Ke sana untuk perburuan lengkapnya; halaman ini untuk
memutuskan cepat.

## Aturan yang mengalahkan provider mana pun

1. **Plafon kuota diukur sebelum beban ditaruh.** Baca batas asli free
   tier-nya, modelkan bebanmu terhadap batas itu, tulis dua-duanya.
   Mentok dulu baru mikir adalah kegagalan, bukan kejutan.
2. **Tiap jalur kritis punya jalur cadangan sejak hari pertama** — provider
   kedua, snapshot cache, mode degradasi. Combo, mix, rotate.
3. **Jangan las mesin ke satu host.** Protokol standar (SQL, S3, SMTP,
   HTTP) supaya lapisan mana pun bisa pindah dalam satu sore.
4. **Free-forever mengalahkan free-trial.** Lapisan yang mulai menagih
   atau kedaluwarsa adalah utang yang ada tanggalnya.
5. **Diagnosis dari kode error resmi**, bukan dari tebakan.

## Lapisan demi lapisan

| Lapisan | Yang diputuskan | Titik awal free-forever* |
|---|---|---|
| Hosting frontend + CDN | SSG/SSR/SPA per jenis halaman | Cloudflare Pages, Vercel, Netlify, GitHub Pages |
| Edge / serverless compute | batas request, cold start, waktu CPU | Cloudflare Workers, Deno Deploy, Vercel Functions |
| Runtime backend | always-on vs scale-to-zero, perilaku sleep | Render, Fly.io, Hugging Face Spaces, VPS kecil |
| Database | SQL vs dokumen vs KV; branching; backup | Supabase, Neon, Turso, kelas PlanetScale, MongoDB Atlas |
| KV / cache | kuota baca/tulis per hari — ukur | Cloudflare KV, Upstash Redis |
| Object / cloud storage | biaya egress dulu, storage belakangan | Cloudflare R2, Backblaze B2, Supabase Storage |
| Auth | login Google/GitHub, passkey, OTP email | Supabase Auth, kelas Clerk, sesi sendiri di DB-mu |
| Realtime | websocket vs SSE; plafon koneksi | Supabase Realtime, kelas Pusher, SSE sendiri |
| Antrean / job / cron | retry, dead-letter, batas jadwal | Cloudflare Queues/Cron, Upstash QStash, GitHub Actions (manual) |
| Email | deliverability: SPF, DKIM, DMARC | Brevo, Resend, Mailjet |
| Pembayaran (Indonesia) | QRIS, virtual account, e-wallet | Midtrans, Xendit, kelas DOKU |
| Pencarian | toleransi typo, ukuran indeks | Meilisearch self-host, kelas Algolia, Postgres FTS |
| AI / LLM | routing model, anggaran token, fallback | gateway kelas OpenRouter, Groq, pool key sendiri |
| Egress / IP / proxy | IP siapa yang dipakai trafik keluar; batas laju per IP; jalur relay saat egress host sempit atau terblokir | Cloudflare Workers sebagai relay, Tailscale, exit VPS murah |
| DNS / domain | anycast, DNSSEC, record sebagai kode | Cloudflare DNS |
| Observability | log, trace, alert, uptime | kelas Sentry, UptimeRobot, PostHog |
| Analitik | menghormati privasi, tanpa utang banner cookie | kelas Plausible, Umami self-host, PostHog |

\* Titik awal, bukan rekomendasi mutlak. Verifikasi free tier terkini di
halaman provider-nya sendiri sebelum membangun di atasnya — kuota berubah,
dan aturan 1 berlaku juga untuk tabel ini.

## Egress, IP, proxy — lapisan yang selalu dilupakan

App-mu juga membuat request **keluar**: API, webhook, mengambil data dari
sumbermu sendiri, mengirim email. Trafik itu keluar dari suatu IP, lewat
suatu jalur egress, dengan batas laju dan reputasinya sendiri. Putuskan
dengan sengaja:

- IP apa yang dilihat pihak ketiga, dan apakah IP itu berbagi dengan
  penyalahguna?
- Apa yang terjadi saat jalur itu kena batas laju atau terblokir — jalur
  keduanya apa, dan bagaimana trafik berpindah?
- Apakah secret dan token terpisah per jalur, supaya satu jalur terblokir
  tidak menjatuhkan produknya sekalian?

## Cara ini menyambung ke checklist

Saat agent membangun dari Integra, dia menyebutkan stack-nya sebagai tabel
— satu baris per lapisan di atas yang benar-benar dibutuhkan produk,
provider, plafon kuota, beban yang diperkirakan, jalur cadangan —
**sebelum** menulis kode. Lapisan tanpa baris adalah lapisan yang tidak
diputuskan siapa pun. Begitu cara "full-stack modern" tetap nyata, bukan
landing page dengan lubang berbentuk database di belakangnya.
