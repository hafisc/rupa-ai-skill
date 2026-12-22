![RUPA](docs/rupa.png)

# RUPA · Bahasa Indonesia

RUPA membantu asisten AI merancang dan menguji website, aplikasi web, serta antarmuka mobile. Setiap proyek dimulai dari kegiatan pengguna.

## Cara RUPA memilih desain

RUPA tidak menetapkan satu gaya visual untuk semua proyek. Tujuan pengguna, karakter merek, isi produk, dan perangkat menentukan susunan halaman.

- [Riset](skills/rupa/references/research.md) membedakan inspirasi visual, perilaku yang sudah diamati, dan aset yang boleh digunakan.
- [Arah desain](skills/rupa/references/directions.md) membandingkan dua susunan berdasarkan tindakan pertama pengguna.
- [Aset dan tipografi](skills/rupa/references/art.md) menyesuaikan potongan foto, bentuk huruf, dan urutan informasi.
- [Interaksi](skills/rupa/references/interaction.md) mencakup respons kontrol, kegagalan, dan pengurangan animasi.
- [Pemeriksaan visual](skills/rupa/references/review.md) menggabungkan tinjauan manual dengan pemeriksaan opsional di browser.

## Perubahan di versi 0.3

RUPA memisahkan evaluasi visual dari pemeriksaan kode. Panduan baru mencakup [sistem desain](skills/rupa/references/system.md), [keputusan proyek](skills/rupa/references/memory.md), dan [animasi](skills/rupa/references/motion.md) dengan alternatif untuk pengguna yang mengurangi gerakan.

[Panduan teknologi](skills/rupa/references/stacks.md) · [Pemeriksaan opsional](skills/rupa/references/automation.md) · [Kompatibilitas](docs/compatibility.md) · [Checksum](packages/rupa-0.3.0.zip.sha256)

## Pemasangan

[Unduh paket RUPA](https://github.com/hafisc/rupa-ai-skill/raw/main/packages/rupa-0.3.0.zip) dan periksa [isinya](skills/rupa).

- **Claude** — unggah ZIP lewat menu penambahan skill atau plugin.
- **Claude Code** — ekstrak dan salin folder rupa ke .claude/skills/rupa dalam proyek. Gunakan /rupa di sesi proyek.
- **Codex** — masukkan permintaan di bawah ini.
- **ChatGPT** — jika tersedia, buka Plugins → Skills → Add lalu pilih unggah sesuai format yang diterima. Jika menu belum ada, lampirkan SKILL.md beserta referensi yang relevan dan minta asisten menerapkannya dalam percakapan tersebut.

```text
$skill-installer install https://github.com/hafisc/rupa-ai-skill/tree/main/skills/rupa
```

## Contoh penggunaan

> Pakai RUPA untuk membuat katalog tenun. Pembeli perlu membandingkan tekstur kain dari ponsel. Cari referensi produk nyata, gunakan foto berlisensi, dan uji saat salah satu gambar gagal dimuat.

> Tinjau halaman laporan kasir tanpa mengubah kode. Cek apakah transaksi bermasalah mudah ditemukan saat antrean panjang.

RUPA memilih modul sesuai kebutuhan. Fitur pencarian, pembuatan gambar, dan pengujian mengikuti alat yang tersedia. Instalasi lintas platform belum diuji langsung. Pemeriksaan keamanan tetap perlu disesuaikan dengan aplikasi.

[Lihat studi desain](skills/rupa/references/studies.md) · [Dokumentasi Inggris dan pengujian](README.md)
