# Prompt Codex — Aset tambahan Brispack (hasil audit 18 Des 2026)

Lanjutan dari `PROMPT-FOTO-PNG-CODEX.md`. Gaya, palet, dan aturan sama persis, jadi hasilnya seragam dengan 16 PNG produk dan 15 foto yang sudah ada.

## Hasil audit singkat

| Bagian situs | Status | Kebutuhan |
|---|---|---|
| Hero (animasi 3D kraft + navy) | Lengkap | — |
| Logo, favicon, ikon aplikasi, logo pembayaran | Lengkap | — |
| Kartu katalog (13 produk) | Lengkap | — |
| **Galeri halaman produk** | **Kurang** | 9 dari 13 produk hanya punya 1 foto. Mailer cetak memakai foto bagian dalam mailer kraft (warnanya tidak cocok). → **Batch D** |
| **Layanan: "Tiga cara cetak"** | **Kosong** | Kartu offset, flexo, dan digital belum bergambar. → **Batch E** |
| **Layanan: finishing** | **Kurang** | Laminasi dan jendela mika belum punya foto. Kartu "Laminasi & bahan" masih memakai flatlay bahan. → **Batch E** |
| Pilihan bahan di kalkulator | Opsional | Tombol bahan masih teks saja. Contoh tekstur memudahkan pembeli. → **Batch G** |
| **Tentang, Fasilitas, Kontak** | **Harus foto asli** | Halaman ini masih memakai foto AI abstrak (mesin cetak, pisau pond, gudang). Untuk perusahaan nyata, foto pabrik, mesin, dan tim **tidak boleh AI**. → **Bagian R** |
| Gambar share (OG 1200×630) | Belum ada | Bisa dirakit dari aset yang sudah ada, tidak perlu prompt. |

Foto `hero-dark`, `hero-lineup`, dan `unboxing-hands` sudah tidak dipakai sejak hero diganti animasi 3D. Tidak perlu dibuat ulang.

## Cara pakai

1. Buka Codex di folder `BRISPACK`.
2. Kirim **Prompt 0** dari `PROMPT-FOTO-PNG-CODEX.md` sekali di awal.
3. Kirim batch di bawah satu per satu, dengan urutan prioritas **D1 → D2 → E → G**.
4. Cek hasilnya di `assets/review/index.html`.
5. Kirim **Prompt Z2** untuk membuat versi web.
6. Beri tahu Claude agar gambar baru dipasang ke mockup.

---

## BATCH D — Sudut tambahan untuk galeri produk (PNG transparan)

Harus terlihat sebagai **barang yang sama** dengan PNG yang sudah ada: ukuran, warna kraft, dan arah cahaya dari depan-kiri. Lampirkan PNG lamanya sebagai referensi bila Codex bisa membaca gambar.

### Prompt D1 — Box (D-01 s.d. D-07)

```
Batch D1: extra gallery views for existing products. Use the BRAND STYLE and the same suffix as batch A1:
"Isolated single product, fully transparent background, centered with 12% margin, 3/4 view from slightly above, soft contact shadow only, no props, no text, no logo, square 2048x2048."
Each new image must look like the SAME physical product as its reference file (same proportions, same kraft/navy tone, same board thickness, same light from front-left). Open the reference file first and match it.

D-01  assets/png/mailer-navy-open.png        (reference: assets/png/mailer-navy-closed.png)
      The navy mailer box with the lid open upright. Outside printed solid deep navy #1C2161 matte; INSIDE is plain natural kraft corrugated; kraft visible on all cut edges; empty clean interior with tuck flap and side ears.
D-02  assets/png/master-box-rsc-open.png     (reference: assets/png/master-box-rsc.png)
      The same brown corrugated shipping carton, no tape, top flaps folded open outward, empty inside, B-flute visible on flap edges.
D-03  assets/png/rigid-white-open.png        (reference: assets/png/rigid-white-ribbon.png)
      The same white rigid gift box with the lid removed and leaning against the base, ribbon untied and lying beside it, inside lined with a plain white card insert with two empty rectangular cavities.
D-04  assets/png/carton-white-tuck-open.png  (reference: assets/png/carton-white-tuck.png)
      The same tall white folding carton with the top tuck flap open and bent back, dust flaps visible, empty.
D-05  assets/png/carton-white-flat.png
      A flat unfolded white folding-carton net (straight tuck end, tall cosmetic box), clean crease lines, top-down orthographic view, no perspective, same style as assets/png/flat-dieline-sheet.png but white ivory board.
D-06  assets/png/food-box-window-open.png    (reference: assets/png/food-box-window.png)
      The same kraft food box with the windowed lid open upright, clear plastic window visible from the inside, empty food-grade interior.
D-07  assets/png/martabak-box-open.png       (reference: assets/png/martabak-box.png)
      The same square flat kraft martabak box with the lid fully open, empty, slightly lighter grease-resistant inner surface.
```

### Prompt D2 — Tas, pouch, pelengkap (D-08 s.d. D-12)

```
Batch D2: same rules and suffix as batch D1.

D-08  assets/png/paper-bag-kraft-flat.png    (reference: assets/png/paper-bag-kraft.png)
      The same kraft paper bag folded flat as delivered, gusset folded in, twisted handles lying flat on top, viewed at a slight angle from above.
D-09  assets/png/paper-bag-navy-side.png     (reference: assets/png/paper-bag-navy.png)
      The same deep navy matte paper bag seen from a side 3/4 angle so the side gusset is visible, close enough to show the rope handle knotted through a reinforced hole.
D-10  assets/png/pouch-kraft-back.png        (reference: assets/png/pouch-kraft.png)
      The same kraft stand-up pouch seen from the back (no window), top zipper slightly open, bottom gusset visible.
D-11  assets/png/sleeve-hangtag-off.png      (reference: assets/png/sleeve-hangtag.png)
      The same white box with the kraft sleeve slid halfway off to one side, the blank kraft hang tag on twine lying in front of it.
D-12  assets/png/insert-in-mailer.png        (reference: assets/png/insert-divider.png and assets/png/mailer-kraft-open.png)
      The same 6-compartment corrugated insert placed inside the open kraft mailer box, holding four small unlabeled amber glass bottles; two compartments empty.
```

---

## BATCH E — Cara cetak & finishing (foto suasana)

Format sama dengan batch B1: **desktop 16:9** dan **HP 4:5** (`-m`). Semua makro, tanpa huruf atau logo.

```
Batch E: print-method and finishing macro photos. Use the BRAND STYLE. For each item generate TWO images:
- desktop: landscape 16:9 (at least 1536 px wide) → path given
- mobile: portrait 4:5, same scene re-composed with the subject centered → same path with "-m" before the extension
All abstract shapes only: no letters, numbers, logos or barcodes.

E-01  assets/photo/print-offset.png
      Extreme macro of a full-colour offset print on white ivory carton: a smooth abstract gradient of navy, silver-grey and a touch of burnt orange, CMYK halftone rosette dots visible at the edge of focus, a folded carton corner in the frame, shallow depth of field.
E-02  assets/photo/print-flexo.png
      Macro of a solid one-colour deep navy geometric shape flexo-printed directly on natural kraft corrugated board, slight ink texture following the paper fibres, corrugated flute visible on the cut edge, raking side light.
E-03  assets/photo/print-digital.png
      A small stack of freshly printed short-run sample sheets (abstract colourful box nets) in the output tray of a compact digital press, soft daylight, clean and modern, no screens with text.
E-04  assets/photo/finishing-laminate.png
      Two deep navy boards side by side on a warm grey surface: the left one matte (soft, no reflection), the right one glossy with a crisp light reflection sliding across it; clear visual contrast between matte and gloss.
E-05  assets/photo/finishing-window.png
      Macro of a die-cut window with a clear plastic film on a kraft food box lid, light passing through the film, clean cut edge with visible board thickness, a blurred pastry inside.
```

---

## BATCH G — Contoh tekstur bahan (opsional)

Untuk tombol bahan di kalkulator. Ukurannya kecil dan dilihat dari atas.

```
Batch G: material swatches, square 1024x1024, top-down orthographic macro, flat even light, no shadows, no text. Each swatch shows the board surface with ONE cut edge along the bottom so thickness/flute is visible.

G-01  assets/swatch/kraft-e-flute.png      natural kraft corrugated, E-flute (thin waves) on the cut edge
G-02  assets/swatch/white-e-flute.png      white-top corrugated, E-flute on the cut edge
G-03  assets/swatch/kraft-b-flute.png      natural kraft corrugated, B-flute (larger waves) on the cut edge
G-04  assets/swatch/greyboard-art.png      2 mm grey chipboard wrapped in smooth white art paper, chipboard visible on the edge
G-05  assets/swatch/greyboard-fancy.png    2 mm grey chipboard wrapped in textured linen-embossed navy fancy paper
G-06  assets/swatch/ivory-350.png          bright white smooth ivory board 350 gsm
G-07  assets/swatch/duplex-310.png         duplex board: white coated top, grey back visible on the edge
G-08  assets/swatch/art-carton-350.png     glossy-smooth white art carton
G-09  assets/swatch/kraft-foodgrade.png    clean food-grade kraft board, smooth even surface
G-10  assets/swatch/kraft-120.png          thin kraft paper 120 gsm, visible fibres, slightly creased
```

---

## Prompt Z2 — Optimasi untuk web

```
Optimize the new images the same way as Prompt Z. Do not modify the master files.
1. Batch D PNGs → assets/png/web/<name>.webp (1200x1200, q82, alpha kept) and <name>-600.webp.
2. Batch E photos → assets/photo/web/<name>-1600.webp, <name>-1200.webp, <name>-m-1080.webp (q78); add their 24 px blurred placeholders to assets/photo/web/placeholders.json.
3. Batch G swatches → assets/swatch/web/<name>-160.webp (160x160, q80).
4. Append every new web file to assets/ASSETS.json (id, path, width, height, bytes, Indonesian alt text).
5. Update assets/review/index.html and LOG.md. Report a size table; same size targets as Prompt Z, swatches < 15 KB.
```

---

## Bagian R — Foto ASLI (tidak boleh AI)

Brispack adalah pabrik nyata. Calon pembeli B2B menilai kredibilitas dari foto pabrik, mesin, dan tim. Foto AI di bagian ini bisa terasa menipu kalau ketahuan. Daftar lengkapnya ada di `ASSET-PROMPTS.md` bagian 9. Yang paling mendesak untuk mockup saat ini:

| Prioritas | Foto | Dipakai di | Menggantikan |
|---|---|---|---|
| 1 | Tampak depan pabrik/gedung (16:9 + 4:5) | Tentang, Kontak | kartu lokasi tanpa foto |
| 1 | Mesin offset SM52 berjalan, lembar keluar | Beranda, Tentang | `press-abstract` |
| 1 | Mesin pond/die-cut saat memotong | Beranda, Fasilitas | `die-cut-abstract` |
| 1 | Gudang dengan palet produk jadi | Beranda, Fasilitas | `warehouse-abstract` |
| 2 | 12 mesin di tabel Fasilitas, 1 foto per mesin (4:3) | Fasilitas | belum ada gambar |
| 2 | Tim: marketing, desain & prepress, produksi, QC (tangan/punggung, atau wajah dengan izin) | Tentang "Yang mengerjakan order Anda" | kartu teks |
| 3 | 20–30 produk klien nyata di latar abu muda | galeri portofolio (belum ada halaman) | — |
| 3 | Logo klien (dengan izin tertulis) | Beranda | — |

Cara memotret: HP terbaru, cahaya siang, lensa bersih, lantai dirapikan, dan setiap shot diambil horizontal dan vertikal. Kirim file aslinya (bukan dari WhatsApp, karena kualitasnya turun). Claude akan memotong, menyesuaikan warna, dan memasangnya.
