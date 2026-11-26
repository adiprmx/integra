# Bantuan

Sebelum membuka issue, cek daftar di bawah. Sebagian besar pertanyaan sudah dijawab dokumen yang ada.

## Dokumen

| Butuh apa | Baca |
|---|---|
| Cara memakai checklist | [`docs/how-to-use.md`](docs/how-to-use.md) |
| Arti istilah | [`docs/glossary.md`](docs/glossary.md) |
| Aturan untuk AI agent | [`docs/ai-instructions.md`](docs/ai-instructions.md), [`AGENTS.md`](AGENTS.md) |
| Prompt siap tempel | [`docs/prompt-templates.md`](docs/prompt-templates.md) |
| Cara kontribusi | [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| Riwayat perubahan | [`CHANGELOG.md`](CHANGELOG.md) |
| Rencana ke depan | [`ROADMAP.md`](ROADMAP.md) |

## Pertanyaan yang sering muncul

**Apakah repo ini aplikasi atau library?**
Tidak. Repo ini kumpulan dokumen dan dua skrip Python. Tidak ada build step, tidak ada dependency.

**Boleh dipakai untuk produk komersial?**
Boleh. Lisensi MIT, tidak ada batasan pemakaian.

**Boleh dipakai untuk produk di luar web?**
Item paling relevan untuk produk web dan SaaS dengan dashboard. Sebagian item lintas-potong (keamanan, legal, aksesibilitas) tetap berlaku untuk aplikasi mobile dan desktop.

**Boleh mengurangi item yang tidak relevan?**
Boleh, di produkmu sendiri. Untuk repo ini, item tidak dihapus — kalau ada item yang salah konsep, buka issue dengan alasan.

**Mengapa angka Punya kecil (35 dari 1006)?**
Karena status `Punya` hanya diberikan kalau terbukti. Angka kecil lebih jujur daripada angka besar tanpa bukti. Status per bagian diisi saat kamu mengaudit produk tertentu.

**Bagaimana AI memakai repo ini?**
Lihat [`docs/prompt-templates.md`](docs/prompt-templates.md). Intinya: kirim `context/integra-context.md` atau tunjuk `AGENTS.md`, lalu beri tugas.

## Melaporkan masalah

- Item kurang tepat, duplikat, atau ejaan salah: pakai issue form **Koreksi item**.
- Usulan item baru: issue form **Usulan item**.
- Bug pada skrip atau CI: issue form **Bug**.
- Temuan keamanan: jangan buka issue publik, ikuti [`SECURITY.md`](SECURITY.md).

## Waktu respons

Maintainer menjawab issue dalam 3–7 hari kerja. PR yang lolos CI dan hanya mengubah dokumen biasanya lebih cepat.
