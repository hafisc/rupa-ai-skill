![RUPA](docs/rupa.png)

# RUPA · Bahasa Indonesia

RUPA membantu asisten AI merancang dan menguji website, aplikasi web, serta antarmuka mobile. Setiap proyek dimulai dari kegiatan pengguna. Coba bandingkan [undangan](examples/rsvp.html) dengan [jadwal film](examples/program.html). Keduanya dapat dibuka secara lokal dan memakai data simulasi.

## Laras & Bima · Undangan pernikahan

![Undangan pernikahan dan pilihan jumlah tamu di desktop dan ponsel](docs/rsvp.jpg)

Pilih hadir untuk mengatur jumlah tamu. Pilihan itu disembunyikan saat tamu berhalangan datang.

## Sela · Pekan film pendek

![Jadwal pemutaran film dan pilihan studio di desktop dan ponsel](docs/program.jpg)

Baca sinopsis film pembuka, pilih studio, lalu tandai film yang ingin ditonton.

[Unduh proyek lengkap](https://github.com/hafisc/rupa-ai-skill/archive/refs/heads/main.zip), ekstrak, lalu buka rsvp.html atau program.html di folder examples. Biarkan folder aset tetap di tempatnya. [Sumber aset](examples/README.md)

## Pemasangan

[Unduh paket RUPA](https://github.com/hafisc/rupa-ai-skill/raw/main/packages/rupa-0.1.0.zip) dan periksa [isinya](skills/rupa).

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
