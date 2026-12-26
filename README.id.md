![RUPA](docs/rupa.png)

# RUPA · v0.4.0

**Cukup satu kalimat. Hasilnya produk yang dirancang, jalan, dan sudah diperiksa.**

RUPA adalah skill untuk asisten AI yang membuat website, aplikasi web, dan aplikasi mobile. RUPA menulis PRD, mencari ide visual yang memang milik topikmu, membangunnya, menutup celah keamanan yang umum, lalu menguji hasilnya.

[English](README.md) · [Unduh skill](https://github.com/hafisc/rupa-ai-skill/raw/main/packages/rupa-0.4.0.zip) · [Baca instruksinya](skills/rupa/SKILL.md)

## Cara pakai

> Bikin aplikasi kasir buat warung makan.

Itu sudah cukup. RUPA bertanya paling banyak sekali, maksimal lima pertanyaan singkat, dan hanya kalau jawabannya mengubah biaya, cakupan, atau data yang disimpan. Kalau punya detail, tambahkan saja:

> Buatkan katalog tenun. Pembeli perlu membandingkan tekstur kain dari ponsel.

> Tinjau halaman laporan kasir tanpa mengubah kode. Cek apakah transaksi bermasalah mudah ditemukan.

> Buat video promosi vertikal 20 detik untuk aplikasi booking kami.

## Yang terjadi setelah itu

| Tahap | Yang kamu dapat |
|---|---|
| [PRD](skills/rupa/references/prd.md) | Dokumen pendek berisi syarat selesai, hak akses, dan kondisi gagal |
| [Desain](skills/rupa/references/expression.md) | Satu ide dari dunia topikmu, langsung terlihat di layar sungguhan |
| Rencana | Arsitektur dan urutan kerja per bagian yang bisa dipakai |
| Pengembangan | Kode yang jalan, termasuk kondisi memuat, kosong, gagal, dan offline |
| [Keamanan](skills/rupa/references/security.md) | Tabel ancaman dengan tes untuk tiap perlindungan, ditambah pemindaian lokal |
| Pengujian | Hasil di lebar layar nyata, dengan keyboard dan animasi dikurangi |
| Rilis | Catatan rilis dan cara mengembalikan versi lama |

[Alur ini](skills/rupa/references/flow.md) menyesuaikan ukuran pekerjaan. Landing page cukup PRD sepuluh baris. Perbaikan kecil langsung dikerjakan.

## Kenapa hasilnya tidak seragam

RUPA tidak punya gaya bawaan. RUPA belajar dari [website yang diukur langsung](skills/rupa/references/studies.md) di desktop dan ponsel serta [19 aplikasi mobile](skills/rupa/references/studies-mobile.md), lalu memeriksa desain terhadap [kebiasaan yang membuat hasil AI terlihat seperti template](skills/rupa/references/patterns.md). [Warna](skills/rupa/references/color.md) diambil dari permintaan dan isi proyekmu, dan selalu datar. Gradasi hanya dipakai kalau kamu memintanya. Sebelum mendesain, RUPA [mengundi tiga susunan halaman yang berbeda](skills/rupa/references/directions.md), supaya dua proyek tidak berakhir dengan tata letak yang sama. Di dalamnya juga ada sebelas [resep interaksi](skills/rupa/references/recipes.md) yang sudah diuji, panduan [mobile](skills/rupa/references/mobile.md) untuk iOS dan Android, dan [metode motion graphic](skills/rupa/references/motion-graphic.md).

## Pemasangan

Periksa [isi folder skill](skills/rupa) lebih dulu. Tidak ada yang berjalan otomatis saat dipasang.

**Claude Code** (2.1.275 atau lebih baru), ketik di dalam sesi:

```text
/plugin install rupa --marketplace hafisc/rupa-ai-skill
```

**Codex, Cursor, OpenCode, dan lainnya**, dari folder proyek dengan Node terpasang:

```sh
npx skills add hafisc/rupa-ai-skill
```

**Claude di web atau desktop**: unduh [ZIP](https://github.com/hafisc/rupa-ai-skill/raw/main/packages/rupa-0.4.0.zip), nyalakan code execution di Settings → Capabilities, lalu unggah ZIP di tempat mengelola skill.

**ChatGPT**: jika tersedia, buka Plugins → Skills → Add. Jika belum, lampirkan SKILL.md dan referensi yang relevan ke percakapan.

**Manual**: ekstrak ZIP lalu salin folder rupa ke .claude/skills di proyek, atau ke folder skill yang dibaca asistenmu.

### Proyek pertamamu

RUPA cukup dipasang sekali, tidak perlu di tiap proyek. Perintah Claude Code di atas berlaku untuk semua proyek. Kalau lewat npx, tambahkan `-g` untuk semua proyek, atau tanpa `-g` untuk folder yang sedang dibuka saja.

1. Buat folder kosong untuk web atau aplikasi baru, lalu buka asistenmu di folder itu. Untuk proyek yang sudah ada, buka saja foldernya.
2. Tulis yang kamu mau, misalnya "Pakai RUPA untuk bikin web kedai kopi". Di Claude Code kamu juga bisa memanggil namanya: `/rupa:rupa` kalau dipasang sebagai plugin, atau `/rupa` kalau disalin manual, lalu tulis permintaanmu.
3. Jawab pertanyaannya kalau ada. Hasilnya muncul di folder itu, lengkap dengan cara membukanya.

## Batasannya

Tidak ada skill yang bisa menjamin aplikasi bebas celah, jadi RUPA melaporkan apa yang sudah dan belum diuji. Yang sudah dicek di tiap platform ada di [kompatibilitas](docs/compatibility.md). Hasil di ponsel sungguhan belum diverifikasi.

[Perubahan](CHANGELOG.md) · [Pengujian](CONTRIBUTING.md) · [Checksum](packages/rupa-0.4.0.zip.sha256) · [Keamanan](SECURITY.md) · [MIT](LICENSE)
