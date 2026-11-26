# Bantuan

English: [`SUPPORT.md`](SUPPORT.md)

Sebagian besar pertanyaan sudah dijawab dokumen. Cek di sini sebelum membuka issue.

## Dokumen

| Butuh | Baca |
|---|---|
| Cara menjalankan audit | [`docs/how-to-use-ID.md`](docs/how-to-use-ID.md) |
| Arti sebuah istilah | [`docs/glossary-ID.md`](docs/glossary-ID.md) |
| Aturan untuk AI agent | [`AGENTS-ID.md`](AGENTS-ID.md), [`docs/ai-instructions-ID.md`](docs/ai-instructions-ID.md) |
| Prompt siap tempel | [`docs/prompt-templates-ID.md`](docs/prompt-templates-ID.md) |
| Cara kontribusi | [`CONTRIBUTING-ID.md`](CONTRIBUTING-ID.md) |
| Apa yang berubah | [`CHANGELOG-ID.md`](CHANGELOG-ID.md) |
| Rencana ke depan | [`ROADMAP-ID.md`](ROADMAP-ID.md) |

## Tanya jawab

**Ini aplikasi atau library?**
Bukan keduanya. Dokumen dan tiga skrip Python. Tanpa build step, tanpa dependency, tanpa instalasi.

**Boleh dipakai komersial?**
Boleh. MIT, tanpa batasan.

**Cocok untuk produk non-web?**
Set item menyasar produk web dan dashboard SaaS. Item lintas-potong (keamanan, legal, aksesibilitas) berlaku juga untuk mobile dan desktop.

**Boleh membuang item yang tidak relevan?**
Di salinanmu sendiri, boleh. Di repo ini item tidak dihapus. Kalau sebuah item salah konsep, buka issue dengan alasannya.

**Mengapa Have hanya 35 dari 1006?**
Karena `Have` butuh bukti. Angka kecil yang jujur lebih berguna daripada angka besar tanpa verifikasi. Status bagian diisi saat kamu mengaudit produk tertentu.

**Bagaimana AI memakai repo ini?**
Lihat [`docs/prompt-templates-ID.md`](docs/prompt-templates-ID.md). Versi singkat: beri agent `context/integra-context.md`, atau tunjuk `AGENTS-ID.md`, lalu beri tugasnya.

**Mengapa isi checklist berbahasa Indonesia?**
Karena proyeknya mulai dari sana. Dokumen dan prompt tersedia dalam bahasa Inggris; penerjemahan item ada di [roadmap](ROADMAP-ID.md).

## Melaporkan masalah

- Item salah, duplikat, atau ejaan: issue form **Koreksi item**.
- Item baru: issue form **Usulan item baru**.
- Bug skrip atau CI: issue form **Bug**.
- Keamanan: jangan buka issue publik, ikuti [`SECURITY-ID.md`](SECURITY-ID.md).

## Waktu respons

Issue dijawab dalam 3–7 hari kerja. PR yang lolos CI dan hanya mengubah dokumen biasanya lebih cepat.
