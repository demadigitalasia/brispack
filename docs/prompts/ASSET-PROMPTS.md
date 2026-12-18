# Brispack — Daftar Aset & Prompt Produksi

> Dokumen kerja untuk membuat semua aset visual website brispack.com (arah desain: **Satsu/Teardown** untuk hero 3D, **Tilanium/Continer** untuk profil pabrik, **SmallFire** untuk galeri produk).
> Pakai prompt di sini di **Codex / ChatGPT (gpt-image)**, dan **Blender** untuk 3D.
> Prompt ditulis dalam bahasa Inggris karena hasil model gambar lebih konsisten.

---

## 0. Cara pakai dokumen ini

1. Kerjakan berurutan: **Logo → Palet → 3D box → PNG → Foto suasana → Tekstur → Ikon → Video → OG/Favicon.** Logo dan palet menentukan semua aset sesudahnya.
2. Setiap prompt gambar = **[BRAND STYLE]** (bagian 2) + prompt aset. Salin blok style di depan prompt.
3. Simpan hasil dengan **nama file persis** seperti di kolom "File" agar langsung cocok dengan website.
4. Buat 3–4 variasi tiap aset, pilih yang terbaik, lalu centang di checklist (bagian 12).
5. Jangan masukkan teks, logo merek lain, atau watermark ke dalam gambar AI.

### Struktur folder hasil

```
assets/
  logo/        # SVG + PNG logo, favicon
  photo/       # foto suasana AI + foto asli pabrik (WebP)
  png/         # produk kemasan transparan (PNG master + WebP)
  texture/     # tekstur tileable
  3d/          # file .blend, GLB, urutan render PNG
  video/       # MP4 loop
  icon/        # SVG ikon
  og/          # gambar share sosial media
```

### Aturan penting: mana yang BOLEH AI, mana yang HARUS asli

| Boleh dibuat AI | Harus foto/video ASLI |
|---|---|
| Hero suasana, latar, tekstur | Mesin & lini produksi Brispack |
| Contoh kemasan generik (tanpa merek) | Produk jadi untuk klien (portofolio) |
| Foto gaya hidup / unboxing generik | Tim, kantor, gudang, armada |
| Ikon, ilustrasi | Logo klien (dengan izin tertulis) |

Alasan: pembeli B2B menilai apakah pabriknya nyata. Foto mesin/portofolio buatan AI yang ketahuan akan merusak kepercayaan dan bisa dianggap menyesatkan. Gambar AI yang tampil di website boleh, selama tidak diklaim sebagai pabrik atau pekerjaan Brispack.

---

## 1. Logo (redesign)

> **Untuk Codex, pakai [PROMPT-LOGO-CODEX.md](PROMPT-LOGO-CODEX.md)** (alur 3 tahap: 6 konsep SVG → finalisasi + paket file → mockup). Prompt di bawah ini untuk eksplorasi gambar di ChatGPT.

### Analisis logo lama

- Monogram **"BP"**: huruf **B** bersudut tajam warna navy, huruf **P** warna silver, dengan potongan diagonal di tengah seperti lipatan kertas.
- Wordmark **"BRIS PACK"**: "BRIS" navy, "PACK" silver, sans-serif tebal.
- Efek 3D logam, emboss, dan bayangan → sulit dicetak 1 warna, buram di ukuran kecil (favicon), dan terlihat "template".

### Arah redesign

- **Pertahankan DNA:** monogram BP, kontras navy–silver, motif lipatan diagonal.
- **Buat flat vector:** tanpa gradien, tanpa efek logam; bekerja di 1 warna (untuk sablon, emboss, hot stamp di box).
- **Motif kemasan:** lipatan/garis die-cut dijadikan bagian huruf, sehingga logo "terasa" seperti box yang terlipat.
- **Wordmark:** "BRISPACK" satu kata (lebih mudah diingat dan dicari), atau "BRIS PACK" dengan jarak tipis; huruf kapital, sans-serif tebal sedikit condensed.

### L-01 — Eksplorasi konsep monogram

```
Redesign of an existing packaging-company logo. Original: an angular monogram "BP" where the "B" is deep navy with sharp faceted cuts and the "P" is silver, joined by a diagonal fold in the middle like folded paperboard, with the wordmark "BRIS PACK" below.
Create 6 refined concepts that keep this DNA: angular "BP" monogram, navy + silver/grey contrast, a diagonal fold or die-cut line integrated into the letters so the mark feels like a folded box.
Style: flat vector, geometric, precise straight edges and consistent angles (45° / 30°), no gradients, no metallic effects, no shadows, no 3D.
Must work in one color, at 16 px favicon size, and when embossed or hot-stamped on a box.
Layout: 3x2 grid on plain white background, each concept with the monogram above the wordmark "BRISPACK" in a bold slightly condensed uppercase sans-serif.
Colors: deep navy #1C2161 and cool silver #A9AFB8 only.
```

### L-02 — Varian lipatan box (isometrik)

```
Flat vector logo mark for "BRISPACK", a custom packaging manufacturer. The letters "B" and "P" are formed from the unfolded net (die-line) of a box: panels as solid shapes, fold lines as thin negative gaps, one corner flap folded diagonally. Geometric, minimal, premium, balanced negative space.
Deep navy #1C2161 for "B", cool silver #A9AFB8 for "P". No gradients, no shadows, no texture. White background. Show the mark alone, then with the wordmark "BRISPACK" to the right in bold uppercase sans-serif.
```

### L-03 — Varian negative-space

```
Minimal monogram logo combining the letters "B" and "P" so that the counter (inner space) of the letters forms the silhouette of a closed box seen in isometric view. Flat vector, sharp angular corners echoing a folded cardboard edge, single solid deep navy #1C2161 on white. Very simple, readable at 16 px. Present on white and reversed (white on navy #1C2161).
```

### L-04 — Wordmark saja

```
Custom wordmark "BRISPACK" for an Indonesian packaging manufacturer. Bold uppercase geometric sans-serif, slightly condensed, tight but even letter spacing. Add one subtle detail: a diagonal cut on the "K" or "A" like a die-cut box corner. "BRIS" in deep navy #1C2161, "PACK" in steel grey #6E7581. Flat vector, no effects, white background. Also show an all-navy version and an all-white version on navy.
```

### L-05 — Presentasi logo pada box (mockup, setelah logo terpilih)

```
Photorealistic product mockup: the provided BRISPACK logo hot-stamped in silver foil on the lid of a matte deep-navy rigid box, and debossed (blind emboss) on a natural kraft mailer box next to it. Soft studio light, warm grey background, 3/4 view, shallow depth of field. Logo must stay exactly as provided — do not redraw or alter it.
```
> Lampirkan file logo terpilih saat menjalankan L-05.

### Setelah konsep terpilih → wajib digambar ulang jadi vektor

Hasil AI berupa raster dan tidak simetris sempurna. **Gambar ulang di Figma/Illustrator/Inkscape** (atau minta Codex menulis SVG dengan grid sudut tetap). Prompt untuk Codex:

```
Recreate the attached logo concept as clean, hand-optimized SVG.
- Use only straight path segments on a 4 px grid with consistent 45° angles; no auto-traced curves.
- Separate groups: #mark-b, #mark-p, #wordmark. Fill colors via CSS variables --navy (#1C2161) and --silver (#A9AFB8).
- Deliver: logo-horizontal.svg, logo-stacked.svg, logo-mark.svg, logo-mono-navy.svg, logo-mono-white.svg.
- viewBox tight to artwork, no transforms, no embedded raster, file < 6 KB each.
- Also export favicon.svg (mark only, simplified for 16 px) and PNG at 32, 180, 192, 512 px.
```

### Paket file logo (hasil akhir)

| ID | File | Keterangan |
|---|---|---|
| L-F1 | `logo/logo-horizontal.svg` | Mark + wordmark sejajar (header website) |
| L-F2 | `logo/logo-stacked.svg` | Mark di atas wordmark |
| L-F3 | `logo/logo-mark.svg` | Monogram saja |
| L-F4 | `logo/logo-mono-navy.svg`, `logo-mono-white.svg` | Satu warna (cetak, emboss, latar gelap) |
| L-F5 | `logo/favicon.svg` + `favicon-32.png`, `apple-touch-icon-180.png`, `icon-192.png`, `icon-512.png` | Favicon & ikon aplikasi |

> Sebelum dipakai resmi/didaftarkan merek: cek kemiripan dengan merek lain di pangkalan data DJKI (pdki-indonesia.dgip.go.id).

---

## 2. Palet & BRAND STYLE (salin ke depan setiap prompt gambar)

Palet diturunkan dari logo (navy + silver) ditambah warna alami bahan kemasan (kraft).

| Peran | Warna | Hex |
|---|---|---|
| Primer | Deep navy | `#1C2161` |
| Primer gelap (latar hero) | Midnight | `#0E1033` |
| Sekunder | Cool silver | `#A9AFB8` |
| Netral gelap | Ink | `#121318` |
| Netral terang | Paper | `#EEECE8` |
| Material | Kraft | `#B98A5A` |
| Aksen CTA | Signal orange | `#E2551F` |

> **Keputusan (disetujui):** pakai aksen oranye `#E2551F`.
> - Dipakai **hemat**: tombol utama (Beli, Masukkan keranjang, Checkout, Bayar), harga, badge promo, dan sorot cahaya tipis di foto/3D.
> - Navy tetap warna utama brand (header, judul, latar hero); silver untuk teks sekunder dan garis.
> - Oranye **tidak** dipakai di logo. Logo tetap navy–silver.
> - Kontras: teks putih di atas `#E2551F` hanya ±3,8:1, jadi cukup untuk teks besar/tebal (≥ 19 px bold) saja. Untuk tombol berteks ukuran biasa, pakai isi tombol oranye gelap `#C2410C` (putih di atasnya ±5,2:1, lolos WCAG AA) atau teks ink `#121318` di atas `#E2551F`.

### [BRAND STYLE] — blok standar

```
STYLE: premium editorial product photography for an Indonesian custom packaging manufacturer.
Palette: deep navy (#1C2161), midnight blue-black (#0E1033), cool silver (#A9AFB8), natural kraft brown (#B98A5A), warm paper grey (#EEECE8), with a very small burnt-orange accent light (#E2551F) only where specified.
Lighting: soft directional studio light, gentle realistic shadows, subtle rim light.
Look: photorealistic, high detail, visible matte paperboard and corrugated textures, shallow depth of field, calm and confident, high-end.
Rules: no text, no letters, no logos, no brand names, no watermark, no people's faces unless specified.
```

---

## 3. Model 3D box (Blender via MCP) — aset utama hero

> **Untuk box hero dengan logo C2, pakai [PROMPT-3D-BLENDER-CODEX.md](PROMPT-3D-BLENDER-CODEX.md)** (Codex + Blender MCP, tahap B-01 s.d. B-12). Prompt 3D-01 s.d. 3D-12 di bawah ini adalah versi lama dan hanya menjadi referensi untuk varian box lain (3D-C s.d. 3D-E).

Hero gaya **Satsu/Teardown**: box berputar, membuka dari pola datar, dan tampilan "exploded" saat halaman di-scroll. Dikerjakan di **Blender (gratis)** yang dikendalikan lewat **Blender MCP** (mis. `blender-mcp`) dari Claude/Codex, **bukan** dengan menulis script manual.

### Cara kerja dengan MCP

1. Buka Blender, aktifkan add-on MCP, klik **Connect**; sambungkan MCP di Claude/Codex.
2. Jalankan prompt **satu tahap per pesan** (3D-01 s.d. 3D-09), jangan sekaligus. Model 3D lewat MCP jauh lebih akurat jika dibangun bertahap.
3. Setelah setiap tahap, minta: **"ambil screenshot viewport dari sudut 3/4 dan perbaiki jika ada yang tidak pas"**.
4. Setelah setiap tahap yang berhasil, minta **"save file sebagai `assets/3d/box-mailer.blend`"** agar bisa kembali jika rusak.
5. Render urutan 150 frame Cycles bisa lama dan membuat MCP timeout. Cek dulu dengan Eevee/preview lewat MCP; render final jalankan dari Blender sendiri (**Render → Render Animation**, atau Ctrl+F12) setelah MCP menyiapkan setting-nya.
6. Satuan: minta MCP memakai **Unit Scale 0.001 (milimeter)** supaya ukuran box sesuai angka di sini.

### 3D-01 — Siapkan scene

```
In Blender, start a clean scene for a product render of a packaging box:
- Delete default cube, camera and light.
- Set units to Metric, Unit Scale 0.001, Length = Millimeters.
- Render engine Cycles, 128 samples, denoise ON (OpenImageDenoise), Film > Transparent ON.
- Color management: View Transform AgX, Look "Medium High Contrast".
- Resolution 1600 x 1600, frame range 1–150, 30 fps.
- Create collections: "Box", "Lights", "Camera", "Exploded".
Then take a viewport screenshot and confirm the settings.
```

### 3D-02 — Bangun mailer box (pola datar dulu)

```
Build a corrugated mailer box (FEFCO 0427 roll-end tuck-top style) in the "Box" collection.
Size: inside length 250 mm, width 180 mm, height 80 mm, board thickness 3 mm.
Build it FLAT first, as its unfolded die-line lying on the ground plane:
- Base panel in the center.
- Front wall, back wall, left wall, right wall attached to each base edge.
- Double-thickness side walls with ears (roll-end style) on the left and right.
- Lid attached to the back wall, with a front tuck flap and two small dust flaps on the lid sides.
Each panel must be a SEPARATE object with real 3 mm thickness (Solidify), named clearly (Base, Wall_Front, Wall_Back, Wall_L, Wall_R, Lid, Lid_Tuck, Dust_L, Dust_R, Ear_L1, Ear_L2, Ear_R1, Ear_R2).
Leave a 1 mm gap between panels at fold lines. Bevel cut edges 0.3 mm.
Take a top-down screenshot to show the full die-line.
```

### 3D-03 — Engsel lipatan (pivot)

```
Prepare every box panel to fold like real cardboard:
- Set each panel's origin exactly on its fold line (the edge shared with its parent panel).
- Parent panels in a chain: walls → Base; Lid → Wall_Back; Lid_Tuck and Dust flaps → Lid; Ears → their side walls.
- Test: rotate all walls 90° up, ears inward, Lid 90° closed and Lid_Tuck 90° down so the box is fully closed, with no intersecting geometry. Take a 3/4 screenshot of the closed box, then reset everything to flat.
Fix any panel that clips or leaves a gap larger than 1 mm.
```

### 3D-04 — Material

```
Create three materials and apply "Kraft" to all box panels:
- "Kraft": Principled BSDF, base color #B98A5A, roughness 0.85, subtle paper fiber bump (Noise texture, scale 400, strength 0.05).
- "White_Board": base #F2F1EE, roughness 0.7.
- "Navy_Board": base #1C2161, roughness 0.6.
On the cut edges, add a corrugated flute look: a wavy normal/bump pattern (Wave texture, bands, scale so waves are ~4 mm apart) only on the thin side faces.
Render a quick Eevee preview of the closed box and show it.
```

### 3D-05 — Logo di tutup

```
Put the BRISPACK logo on the top of the Lid:
- Load image assets/logo/logo-mark.png (PNG with alpha).
- UV-unwrap the Lid top face to 0–1, keep the logo centered at about 40% of the lid width, aspect ratio preserved.
- Version A "Deboss": logo slightly darker kraft (#8E6A45) and pressed in using the logo alpha as a bump (strength 0.3, inverted).
- Version B "Silver foil": use Navy_Board for the box and make the logo metallic 1.0, roughness 0.25, color #C9CDD3, masked by the logo alpha.
Make it easy to switch between A and B (e.g. a Mix shader factor). Show a close-up render of each.
```
> Butuh logo final dari bagian 1 (L-F3) dalam bentuk PNG 2048 px.

### 3D-06 — Cahaya & kamera

```
Lighting and camera for a premium product hero:
- Key light: large soft Area light front-left, warm white.
- Rim light: Area light behind-right, cool silver-white, strong enough to outline the edges.
- Accent: small Area light behind the box with color #E2551F at low power, for a faint orange glow.
- Fill: low-power Area light front-right.
- Camera: 50 mm lens, 3/4 view from slightly above (about 25°), box centered with ~10% margin at every frame of the animation.
Render a single Cycles frame of the closed box at 800 px and show it.
```

### 3D-07 — Animasi

```
Animate the box over frames 1–150 with smooth ease in/out:
- 1–60: the flat die-line folds into a box (walls rise first, then ears fold in, staggered by 4 frames each).
- 60–90: the Lid closes and the tuck flap tucks into the front.
- 90–150: the closed box rotates 360° around Z with a slight 12° tilt; the last frame must match the first rotation pose so it can loop.
Keep the box centered in camera the whole time.
Show viewport screenshots at frames 1, 40, 75, 100 and 150.
```

### 3D-08 — Output render

```
Set up outputs (do not start the long render if it would time out; just prepare and tell me):
- Animation: PNG, RGBA, 8-bit color depth, to assets/3d/render/seq/box_####.png, 1600x1600, frames 1–150.
- Still frame 150 at 2400x2400 → assets/3d/render/hero_closed.png
- Still frame 75 (lid half open) at 2400x2400 → assets/3d/render/hero_open.png
Render the two stills now. Save the .blend.
```
> Urutan animasi (150 frame) render sendiri dari Blender: **Render → Render Animation**.

### 3D-09 — Export GLB

```
Export two GLB files:
- assets/3d/export/box.glb: the closed box at frame 150, transforms applied, materials and textures embedded, Y-up, no cameras/lights.
- assets/3d/export/box_net.glb: the flat die-line state (frame 1).
Keep each under 3 MB (reduce texture size to 1024 px if needed). Report the file sizes.
```

### 3D-10 — Tampilan exploded (gaya Teardown)

```
In the "Exploded" collection, make a separate exploded-view composition:
- Duplicate the closed box. Separate into: Lid, Body, a corrugated insert with 2 compartments (new object, kraft, 3 mm), and a generic unlabeled product (simple glass bottle with silver cap, cylinder 50 mm x 140 mm).
- Stack them vertically on one axis with 40 mm gaps: Lid on top, then product, then insert, then Body.
- Add thin dashed guide lines (grey #A9AFB8) connecting the parts along the stack axis.
- Same lights, transparent background, camera 3/4 slightly lower.
Render to assets/3d/render/exploded.png at 2400x2400 and save the .blend.
```

### 3D-11 — Varian box lain

Ulangi tahap 3D-02 s.d. 3D-09 dengan prompt berikut sebagai pengganti 3D-02. Simpan tiap varian sebagai file .blend terpisah.

| ID | Model | Material | Output | Prompt ganti 3D-02 |
|---|---|---|---|---|
| 3D-A | Mailer box 250×180×80 | Kraft + logo deboss | urutan PNG hero + GLB | (pakai 3D-02 apa adanya) |
| 3D-B | Mailer box 250×180×80 | Navy + logo foil silver | still `hero_navy.png` | Pakai file 3D-A, cukup ganti material ke Navy_Board dan logo ke versi B. |
| 3D-C | Rigid box tutup-alas 200×200×90 | Navy matte | still + GLB | `Build a two-piece telescope rigid box: base 200x200x90 mm and a separate lid 204x204x30 mm, 2 mm greyboard wrapped in paper (wrap folds visible on the inside edges). Animation: lid lifts 60 mm and tilts 20°, then the closed box rotates 360°.` |
| 3D-D | Box makanan window 200×200×60 | Kraft | still | `Build a square kraft food box 200x200x60 mm with a hinged lid and a clear window 120x120 mm cut in the lid (transparent PET film, slight reflection).` |
| 3D-E | Folding carton tuck-end 60×60×160 | Putih | still | `Build a straight tuck-end folding carton 60x60x160 mm, 0.5 mm board, with top and bottom tuck flaps and dust flaps; flat die-line first, then fold.` |
| 3D-F | Exploded | Kraft + navy | `exploded.png` | (lihat 3D-10) |

### 3D-12 — Optimasi untuk web (prompt Codex)

```
Write a Node script `optimize-seq.mjs` using sharp that converts assets/3d/render/seq/box_####.png into
assets/3d/seq/box_###.webp at 1200 px (quality 80, alpha kept) and a 600 px mobile set in assets/3d/seq-m/.
Report total size; target < 6 MB desktop, < 2.5 MB mobile. Also run gltf-transform (meshopt + webp textures) on assets/3d/export/box.glb → assets/3d/box.glb, target < 1.5 MB.
```

---

## 4. Produk kemasan PNG transparan

> **Untuk Codex, pakai [PROMPT-FOTO-PNG-CODEX.md](PROMPT-FOTO-PNG-CODEX.md)** (batch siap kirim + optimasi web).

Untuk katalog, kartu produk, dan elemen melayang. **Akhiri setiap prompt dengan:**

```
Isolated single product, fully transparent background (PNG with alpha), centered, 3/4 view from slightly above, soft contact shadow only, no props, no text, no logo, 2048x2048.
```

| ID | File | Prompt (setelah [BRAND STYLE]) |
|---|---|---|
| P-01 | `png/mailer-kraft-closed.png` | Plain natural kraft corrugated mailer box, closed, crisp folded edges, visible corrugated flute on the front edge. |
| P-02 | `png/mailer-kraft-open.png` | Same kraft mailer box, lid open upright, empty clean interior, visible tuck flap. |
| P-03 | `png/mailer-navy-closed.png` | Deep navy #1C2161 printed corrugated mailer box, matte finish, closed. |
| P-04 | `png/rigid-navy-lid.png` | Deep navy matte rigid two-piece gift box, lid lifted and leaning on the base, silver foil edge line. |
| P-05 | `png/rigid-white-ribbon.png` | White rigid gift box with lid, thin silver satin ribbon, premium. |
| P-06 | `png/carton-white-tuck.png` | White folding carton tuck-end box for cosmetics, tall rectangular, clean edges. |
| P-07 | `png/master-box-rsc.png` | Large brown corrugated shipping master carton (RSC), taped closed with plain kraft tape. |
| P-08 | `png/food-box-window.png` | Kraft food box with clear window on the lid, empty. |
| P-09 | `png/martabak-box.png` | Square flat kraft box typical for Indonesian martabak, lid closed, plain. |
| P-10 | `png/paper-bag-kraft.png` | Kraft paper shopping bag with twisted paper handles, standing. |
| P-11 | `png/paper-bag-navy.png` | Deep navy matte paper bag with rope handles, premium boutique style. |
| P-12 | `png/pouch-kraft.png` | Kraft stand-up pouch with zipper and clear window strip. |
| P-13 | `png/sleeve-hangtag.png` | Kraft paper sleeve wrapped around a plain box with a small blank hang tag. |
| P-14 | `png/insert-divider.png` | Corrugated cardboard insert with 6 square dividers, top view. |
| P-15 | `png/box-stack.png` | Stack of three nested boxes: navy rigid, white carton, kraft mailer, slightly offset. |
| P-16 | `png/flat-dieline-sheet.png` | Flat unfolded printed box die-cut net, kraft board, top-down orthographic view. |

**Setelah dibuat:** cek tepi transparan (hapus sisa latar putih), lalu ekspor juga versi `*.webp` (lebar 1200 px, kualitas 82).

> P-01 s.d. P-05 juga bisa diambil dari render Blender (bagian 3) agar bentuknya konsisten persis dengan hero.

---

## 5. Foto suasana (AI)

> **Untuk Codex, pakai [PROMPT-FOTO-PNG-CODEX.md](PROMPT-FOTO-PNG-CODEX.md)** (batch siap kirim + optimasi web).

Rasio dan ukuran: **desktop 16:9, 2400×1350**; buat juga **versi HP 4:5, 1080×1350** dengan komposisi tengah.

| ID | File | Bagian website | Prompt (setelah [BRAND STYLE]) |
|---|---|---|---|
| F-01 | `photo/hero-dark.webp` | Hero utama | A single closed kraft mailer box on a dark matte pedestal, deep midnight blue background (#0E1033), dramatic silver rim light from the left, faint burnt-orange glow behind the box, large empty negative space on the left half for headline text, low cinematic angle. |
| F-02 | `photo/hero-lineup.webp` | Hero alternatif | Row of six different custom packages (mailer, rigid gift box, folding carton, paper bag, pouch, food box) on a long warm grey surface, evenly spaced, side light, wide panoramic composition. |
| F-03 | `photo/flatlay-materials.webp` | Bagian bahan | Top-down flat lay of packaging material samples: corrugated board cross-sections, kraft paper, white ivory board, black board, foil swatches, emboss samples, neatly arranged on warm grey paper. |
| F-04 | `photo/finishing-foil.webp` | Bagian finishing | Extreme macro of silver hot-foil stamping and blind emboss on navy matte board, raking light revealing relief, shallow depth of field. |
| F-05 | `photo/finishing-spotuv.webp` | Bagian finishing | Macro of glossy spot UV pattern on matte black board, light reflection sliding across, abstract. |
| F-06 | `photo/unboxing-hands.webp` | Gaya hidup | Hands (no face visible) opening a navy rigid box with tissue paper inside, generic unlabeled skincare bottle, soft window daylight, editorial. |
| F-07 | `photo/food-martabak.webp` | Industri kuliner (gaya SmallFire) | Indonesian martabak manis in an open plain kraft box on a dark wooden table, warm moody light, gentle steam, appetizing, dark background. |
| F-08 | `photo/food-coffee.webp` | Industri F&B | Takeaway coffee cups and a kraft paper bag with pastries on a café counter, warm morning light, shallow depth of field, no logos. |
| F-09 | `photo/cosmetic-carton.webp` | Industri kosmetik | Minimal white folding cartons and an unlabeled glass serum bottle on travertine stone, soft shadows, pale warm light. |
| F-10 | `photo/ecommerce-shipping.webp` | Industri e-commerce | Stacked kraft mailer boxes ready to ship on a packing table with tape dispenser and plain shipping labels (blank), bright clean daylight. |
| F-11 | `photo/fashion-bag.webp` | Industri fashion | Navy paper shopping bag with rope handles next to folded garments on a light oak bench, boutique interior blurred behind. |
| F-12 | `photo/press-abstract.webp` | Latar section produksi (BUKAN klaim pabrik) | Abstract close-up of printed carton sheets moving through steel rollers of an offset press, motion blur, cool navy and silver tones with a thin orange light streak, industrial mood, no people. |
| F-13 | `photo/die-cut-abstract.webp` | Latar section dieline | Close-up of a steel die-cutting rule pressing into kraft board, sharp detail on the blade, shallow depth of field, cinematic. |
| F-14 | `photo/warehouse-abstract.webp` | Latar pengiriman | Rows of neatly stacked kraft cartons on pallets in a clean warehouse, soft volumetric light from high windows, no people, no signage. |
| F-15 | `photo/cta-bg.webp` | Latar CTA | Dark navy textured paper surface with a single kraft box corner entering the frame from the right, lots of empty space, subtle vignette. |

> F-12, F-13, F-14 hanya untuk latar/suasana. Bagian yang menyebut "pabrik kami", "mesin kami" wajib memakai foto asli (bagian 9).

---

## 6. Tekstur (tileable)

Akhiri prompt dengan: `seamless tileable texture, flat even lighting, top-down orthographic, no shadows, no text, 2048x2048.`

| ID | File | Prompt |
|---|---|---|
| T-01 | `texture/kraft.webp` | Natural brown kraft paper with subtle long fibers and tiny specks. |
| T-02 | `texture/corrugated-edge.webp` | Corrugated cardboard cross-section edge, repeating flute waves, macro. |
| T-03 | `texture/paper-grain.webp` | Very subtle warm grey uncoated paper grain, low contrast (for page background). |
| T-04 | `texture/navy-board.webp` | Deep navy matte paperboard with faint linen emboss pattern. |
| T-05 | `texture/greyboard.webp` | Recycled grey chipboard with visible fibers. |
| T-06 | `texture/noise-film.webp` | Fine monochrome film grain noise, 50% grey, for overlay (512x512 is enough). |

---

## 7. Ikon (SVG)

Minta Codex membuat satu set ikon konsisten (lebih rapi daripada ikon dari model gambar):

```
Create a consistent SVG icon set for a packaging manufacturer website.
Style: 24x24 viewBox, 1.75 px stroke, round caps and joins, no fills, currentColor, geometric, matching Lucide icon style.
Icons (file names):
 box-mailer, box-rigid, box-carton, box-food, paper-bag, pouch, master-carton,
 dieline, fold, ruler-size, layers-material, printer-offset, color-cmyk, foil-stamp, emboss, spot-uv, window-cut, laminate,
 proof-check, factory, machine-gear, conveyor, truck, courier-box, map-pin, clock-leadtime, calendar,
 calculator, cart, credit-card, qris, bank-va, wallet-paylater, shield-check, receipt, chat-whatsapp, upload-file, leaf-recycle
Deliver each as assets/icon/<name>.svg plus a single sprite assets/icon/sprite.svg with <symbol id="i-<name>">.
Optimize with SVGO; each file < 1 KB.
```

---

## 8. Video loop (opsional — Sora / Runway / Kling)

Spesifikasi: **MP4 H.264, tanpa audio, 6–10 detik, loop mulus, 1920×1080 < 8 MB**, plus versi HP 1080×1350. Buat juga poster frame (`.webp`).

| ID | File | Prompt |
|---|---|---|
| V-01 | `video/hero-box-orbit.mp4` | Slow cinematic orbit around a closed kraft mailer box on a dark pedestal, deep navy background, silver rim light, faint orange glow, seamless loop, no text, no logos. |
| V-02 | `video/fold-sequence.mp4` | Top-down shot of a flat kraft die-cut sheet folding itself into a box, stop-motion feel, clean warm grey background, seamless loop. |
| V-03 | `video/foil-macro.mp4` | Macro slider shot across silver foil stamping on navy board, light glinting, shallow depth of field, loop. |
| V-04 | `video/press-abstract.mp4` | Abstract printed sheets running through press rollers, motion blur, navy and silver tones, loop. (latar saja) |

> Video pabrik asli (bagian 9) lebih berharga daripada V-04. Kalau sudah ada, V-04 tidak perlu.

---

## 9. Daftar foto & video ASLI (shot list untuk difoto sendiri)

Tidak perlu prompt; cukup HP terbaru, cahaya siang, lensa bersih. Ambil **horizontal (16:9)** dan **vertikal (4:5)** untuk setiap shot.

### Foto
- [ ] Tampak depan pabrik/gedung (pagi, langit cerah)
- [ ] Lini produksi lebar (wide), tanpa barang berantakan
- [ ] Tiap mesin utama: cetak offset, pond/die-cut, laminasi, lem/folder-gluer, flexo, potong kertas (close-up + wide)
- [ ] Operator bekerja (tangan/punggung; minta izin jika wajah terlihat)
- [ ] Proses: plat cetak, cek warna, lembar cetak keluar mesin, pisau pond, lipat-lem
- [ ] Tumpukan produk jadi di palet
- [ ] Gudang bahan (roll kertas, lembar karton)
- [ ] 20–30 produk portofolio terbaik di latar polos (abu muda/putih), cahaya lembut, dari depan + 3/4 + detail finishing
- [ ] Tim / kantor / ruang sampel
- [ ] Armada/pengemasan siap kirim

### Video (klip 5–15 detik, stabil, 4K/1080p 30fps)
- [ ] Mesin cetak berjalan (close-up rol & lembar keluar)
- [ ] Mesin pond memotong
- [ ] Box dilipat & dilem
- [ ] Tumpukan produk bergerak di konveyor
- [ ] Gerak pelan menyusuri lini produksi (walk-through)

### Logo klien
- [ ] Daftar klien yang **mengizinkan** logonya tampil (izin tertulis/email)
- [ ] File logo resmi dari klien (SVG/PNG)

---

## 10. Gambar share & ikon aplikasi

| ID | File | Isi |
|---|---|---|
| O-01 | `og/og-default.png` (1200×630) | Latar midnight navy, render box 3D-A di kanan, logo + tagline di kiri. Buat dengan Codex sebagai HTML→PNG atau di Figma (jangan biarkan AI menggambar teks). |
| O-02 | `og/og-shop.png` (1200×630) | Variasi untuk halaman katalog: box-stack P-15 + "Pesan kemasan custom online". |
| O-03 | Favicon set | Dari L-F5. |

Prompt Codex untuk O-01:

```
Create og/og-default.png (1200x630) by rendering an HTML template with Playwright:
background #0E1033 with subtle T-06 noise overlay, assets/3d/render/hero_closed.png on the right (height 520 px),
logo-horizontal.svg in white at top-left (height 48 px), headline "Kemasan custom, dicetak sesuai spek." in white, bold sans-serif 64 px, max 2 lines,
subline "Pesan & bayar online · Kirim ke seluruh Indonesia" in #A9AFB8 28 px. Also output og-shop.png variant using png/box-stack.png.
```

---

## 11. Spesifikasi teknis akhir untuk website

| Jenis | Format | Ukuran target |
|---|---|---|
| Foto | WebP (+ AVIF opsional) | lebar 2400 px & 1200 px, < 400 KB |
| PNG produk | PNG master + WebP alpha | 2048 px master, 1200 px web |
| Urutan 3D (scroll) | WebP alpha | 120–150 frame, 1200 px, total < 6 MB (HP < 2,5 MB) |
| Model 3D | GLB (meshopt) | < 1,5 MB |
| Video | MP4 H.264, tanpa audio | 1080p < 8 MB + poster WebP |
| Logo & ikon | SVG | < 6 KB / < 1 KB |
| Tekstur | WebP | 2048 px (noise 512 px) |

**Penamaan:** huruf kecil, pisah dengan tanda hubung, tanpa spasi (contoh `mailer-kraft-closed.webp`).

---

## 12. Checklist produksi

| ID | Aset | Alat | Prioritas | Status |
|---|---|---|---|---|
| L-01..L-04 | Konsep logo | ChatGPT/Codex | P0 | [ ] |
| L-F1..F5 | Logo vektor final + favicon | Figma/Codex SVG | P0 | [ ] |
| — | Keputusan palet: navy–silver + aksen oranye | — | P0 | [x] |
| 3D-01..10 | Mailer box via Blender MCP | Blender MCP | P0 | [ ] |
| 3D-A | Urutan hero + GLB | Blender MCP | P0 | [ ] |
| 3D-B..F | Varian box & exploded | Blender MCP | P1 | [ ] |
| P-01..P-16 | PNG produk | ChatGPT / Blender | P0 (P-01..P-10), P1 sisanya | [ ] |
| F-01..F-15 | Foto suasana | ChatGPT | P0 (F-01, F-03, F-04, F-07, F-10), P1 sisanya | [ ] |
| T-01..T-06 | Tekstur | ChatGPT | P1 | [ ] |
| Ikon | Set SVG | Codex | P0 | [ ] |
| V-01..V-04 | Video loop | Sora/Runway | P2 | [ ] |
| Bagian 9 | Foto/video asli pabrik & portofolio | HP/kamera | **P0** | [ ] |
| O-01..O-02 | Gambar share | Codex/Figma | P1 | [ ] |

Setelah aset P0 siap, taruh di folder `assets/` sesuai struktur di atas. Mockup akan diganti dari ilustrasi SVG ke aset asli.
