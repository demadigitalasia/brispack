# Brispack

Website dan toko online brispack.com, plus Monitoring Management System internal (app.brispack.com), untuk PT Bris Pack Indonesia. Kebutuhan lengkap ada di [PRD](docs/PRD-Brispack.md).

## Isi folder

```
BRISPACK/
├── docs/
│   ├── PRD-Brispack.md            kebutuhan produk (website, toko, sistem)
│   └── prompts/                   prompt untuk Codex
│       ├── ASSET-PROMPTS.md       daftar semua aset dan prompt induk
│       ├── PROMPT-LOGO-CODEX.md   logo C2 (selesai)
│       ├── PROMPT-FOTO-PNG-CODEX.md  foto suasana dan PNG produk (selesai)
│       └── PROMPT-3D-BLENDER-CODEX.md  box 3D hero, tahap B-01 s.d. B-12
├── assets/
│   ├── logo/       logo final C2, favicon, font; aturan pakai di BRAND.md
│   │   └── concepts/   eksplorasi logo (catatan di NOTES.md)
│   ├── photo/      foto suasana; web/ = WebP siap pakai
│   ├── png/        PNG produk transparan; web/ = WebP siap pakai
│   ├── icon/       ikon SVG dan sprite.svg
│   ├── payment/    logo resmi metode pembayaran dari Midtrans (sumber di SOURCE.md)
│   ├── review/     galeri review foto/PNG (index.html) dan LOG.md
│   ├── 3d/         box 3D Blender
│   │   ├── box-mailer.blend       file master (animasi 150 frame)
│   │   ├── box-mailer-navy.blend  varian navy + foil perak
│   │   ├── scripts/   skrip Blender per tahap
│   │   ├── tex/       tekstur logo dan pola dalam
│   │   ├── render/    PNG hasil render (seq/ = urutan frame, stills/)
│   │   ├── seq/, seq-m/  WebP urutan frame kraft untuk web (desktop, mobile)
│   │   ├── seq-navy/, seq-navy-m/  WebP urutan frame varian navy foil
│   │   ├── export/    GLB untuk viewer 3D
│   │   ├── review/    gambar cek per tahap
│   │   ├── versions/  cadangan .blend per tahap
│   │   └── LOG.md     catatan kerja per tahap
│   └── ASSETS.json  daftar aset
├── mockup/
│   ├── index.html         mockup website terbaru
│   └── v1-kraftline.html  mockup versi lama (arsip)
└── scripts/
    └── optimize-3d.py     konversi render ke WebP + manifest.json
```

## Melihat mockup

Buka lewat server lokal dari root project (gambar dipanggil dengan path `../assets/`):

```bash
python3 -m http.server 8000
```

Lalu buka http://localhost:8000/mockup/.

## Status

- Logo C2, foto, PNG produk, dan ikon: selesai.
- Box 3D: tahap B-01 s.d. B-13 selesai, termasuk urutan frame kraft dan navy foil untuk web.
- Mockup: hero memutar urutan frame 3D saat discroll, dengan tombol Kraft / Navy foil. Halaman P0 dari PRD sudah ada: toko (katalog, kategori, produk, keranjang, checkout, lacak), Tentang, Mesin & fasilitas, Layanan, Industri, Minta penawaran, Kontak, Syarat & ketentuan, Pengembalian, Privasi.
- Belum (P1/opsional): akun pembeli, portofolio, blog, FAQ, versi EN, unduh katalog PDF. Halaman hukum masih draf contoh dan perlu ditinjau konsultan hukum.
- Belum: foto dan video asli pabrik, mesin, tim, dan portofolio klien (wajib asli, bukan AI).
