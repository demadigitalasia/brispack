# Prompt Codex — Foto Suasana & PNG Produk Brispack

Cara pakai:
1. Buka Codex di folder project `BRISPACK` (fitur pembuatan gambar harus aktif).
2. Kirim **Prompt 0** sekali di awal (aturan & gaya untuk seluruh sesi).
3. Kirim prompt batch **satu per satu** (A1 → A2 → B1 → B2 → B3). Satu batch = 5–8 gambar, supaya tidak timeout dan mudah dicek.
4. Setelah tiap batch, buka `assets/review/index.html` untuk melihat hasil, lalu minta perbaikan per ID (contoh: "ulangi P-04, tutupnya terlalu tinggi").
5. Terakhir kirim **Prompt Z** untuk optimasi file web.

Urutan prioritas: **PNG produk dulu** (dipakai di katalog dan hero), lalu foto suasana.

> Ingat: foto mesin, pabrik, tim, dan portofolio klien **harus foto asli** (lihat `ASSET-PROMPTS.md` bagian 9). Prompt di sini hanya untuk suasana, latar, dan contoh kemasan generik.

---

## Prompt 0 — Aturan sesi (kirim sekali di awal)

```
We are producing image assets for brispack.com, the website of an Indonesian custom packaging manufacturer (mailer boxes, rigid gift boxes, folding cartons, food boxes, paper bags, pouches). Use your image generation tool for every image in this session and follow these rules for ALL images I request.

BRAND STYLE (apply to every prompt):
Premium editorial product photography. Palette: deep navy #1C2161, midnight blue-black #0E1033, cool silver #A9AFB8, natural kraft brown #B98A5A, warm paper grey #EEECE8. A very small burnt-orange accent light #E2551F only when a prompt asks for it. Soft directional studio light, gentle realistic shadows, subtle rim light. Photorealistic, high detail, visible matte paperboard and corrugated textures, shallow depth of field, calm, confident, high-end.

HARD RULES:
- No text, letters, numbers, logos, brand names, barcodes or watermarks anywhere in the image. Labels, tags and stickers must be blank.
- No people's faces. Hands are allowed only when a prompt says so.
- Packaging must look physically correct: real cardboard thickness, straight folds, believable flaps, no melted or impossible geometry.
- Consistent look across the whole set (same light direction: key light from front-left).

FILES:
- Save each image exactly at the path given in its prompt. Create folders if needed.
- Keep the original generated file as master (PNG). Do not upscale with blur.
- After each batch, update assets/review/index.html: a simple dark-grey page (no external assets) that shows every generated image with its ID, file path and pixel size; transparent PNGs shown on a checkerboard background. Also write assets/review/LOG.md with ID, path, prompt used, and any issue you noticed.

QUALITY CHECK after every batch (fix before reporting):
- Open each image and check: no text/logos appeared, geometry is correct, colors follow the palette, nothing is cropped unintentionally.
- For transparent PNGs: verify the file really has an alpha channel and the background is fully transparent (check corner pixels alpha = 0), with no white halo around edges.
Reply "ready" and wait for batch prompts.
```

---

## BATCH A — PNG produk transparan

Spesifikasi semua PNG: **2048×2048, latar transparan (alpha), produk di tengah, tampak 3/4 dari sedikit atas, bayangan kontak tipis, tanpa properti lain.**

### Prompt A1 — Box (P-01 s.d. P-08)

```
Batch A1: transparent product PNGs. For each item use the BRAND STYLE and append:
"Isolated single product, fully transparent background, centered with 12% margin, 3/4 view from slightly above, soft contact shadow only, no props, no text, no logo, square 2048x2048."
Use the transparent background option of the image tool. If true transparency is not available, generate on a plain seamless #EEECE8 background and remove the background locally (e.g. rembg or an equivalent tool), then clean the edges so there is no halo; keep a soft contact shadow as semi-transparent pixels.

P-01  assets/png/mailer-kraft-closed.png
      Plain natural kraft corrugated mailer box, closed, crisp folded edges, visible corrugated flute on the front cut edge.
P-02  assets/png/mailer-kraft-open.png
      The same kraft mailer box with the lid open upright, empty clean interior, visible tuck flap and side ears.
P-03  assets/png/mailer-navy-closed.png
      Corrugated mailer box printed solid deep navy #1C2161 on the outside, matte finish, natural kraft visible on the cut edges, closed.
P-04  assets/png/rigid-navy-lid.png
      Deep navy matte rigid two-piece gift box; the lid is lifted and leaning against the base at an angle; thin silver foil line along the lid edge.
P-05  assets/png/rigid-white-ribbon.png
      White rigid gift box with lid, wrapped with a thin silver satin ribbon tied in a small flat bow, premium.
P-06  assets/png/carton-white-tuck.png
      Tall white folding carton with straight tuck ends, for cosmetics, clean sharp edges, closed.
P-07  assets/png/master-box-rsc.png
      Large brown corrugated shipping carton (regular slotted container), taped closed with plain kraft paper tape.
P-08  assets/png/food-box-window.png
      Kraft food box with a clear plastic window on the lid, empty, lid closed.
```

### Prompt A2 — Box makanan, tas, pouch, komposisi (P-09 s.d. P-16)

```
Batch A2: same rules and suffix as batch A1.

P-09  assets/png/martabak-box.png
      Square flat kraft box typical for Indonesian martabak, 30x30x6 cm proportions, lid closed, plain, no print.
P-10  assets/png/paper-bag-kraft.png
      Kraft paper shopping bag with twisted paper handles, standing upright, slightly open at the top.
P-11  assets/png/paper-bag-navy.png
      Deep navy #1C2161 matte paper shopping bag with navy rope handles, premium boutique style, standing.
P-12  assets/png/pouch-kraft.png
      Kraft stand-up pouch with a zipper and a narrow vertical clear window strip, standing.
P-13  assets/png/sleeve-hangtag.png
      Plain white box with a kraft paper sleeve wrapped around its middle and a small blank kraft hang tag on twine.
P-14  assets/png/insert-divider.png
      Corrugated cardboard insert with 6 square compartments, viewed from above at a slight angle.
P-15  assets/png/box-stack.png
      Stack of three different boxes, slightly offset: navy rigid box at the bottom, white folding carton lying on it, small kraft mailer on top.
P-16  assets/png/flat-dieline-sheet.png
      A flat unfolded die-cut box net (mailer box) in kraft board with visible crease lines, top-down orthographic view, no perspective.
```

---

## BATCH B — Foto suasana

Spesifikasi: **desktop 16:9 (landscape)** + **versi HP 4:5 (portrait)** dengan komposisi yang sama tapi subjek di tengah.

### Prompt B1 — Hero & detail material (F-01 s.d. F-05)

```
Batch B1: mood photos. Use the BRAND STYLE. For each item generate TWO images:
- desktop: landscape 16:9 (largest size available, at least 1536 px wide) → path given
- mobile: portrait 4:5, same scene re-composed with the subject centered → same path with "-m" before the extension
Leave the described negative space for headline text where mentioned.

F-01  assets/photo/hero-dark.png
      A single closed kraft mailer box on a dark matte pedestal, deep midnight-navy background (#0E1033), dramatic silver rim light from the left, a faint burnt-orange glow (#E2551F) behind the box, large empty negative space on the left half for a headline, low cinematic camera angle.
F-02  assets/photo/hero-lineup.png
      A row of six different custom packages (kraft mailer, navy rigid gift box, white folding carton, kraft paper bag, kraft pouch, kraft food box) evenly spaced on a long warm grey surface, side light, wide panoramic composition, empty space above.
F-03  assets/photo/flatlay-materials.png
      Top-down flat lay of packaging material samples: corrugated board cross-sections, kraft paper, white ivory board, black board, silver foil swatches and emboss samples, neatly arranged in a grid on warm grey paper.
F-04  assets/photo/finishing-foil.png
      Extreme macro of silver hot-foil stamped geometric pattern and blind emboss on deep navy matte board, raking light revealing the relief, shallow depth of field. Abstract shapes only, no letters.
F-05  assets/photo/finishing-spotuv.png
      Macro of a glossy spot UV geometric pattern on matte black board, a soft light reflection sliding across it, abstract, no letters.
```

### Prompt B2 — Industri klien (F-06 s.d. F-11)

```
Batch B2: same rules as batch B1 (desktop 16:9 + mobile 4:5 "-m").

F-06  assets/photo/unboxing-hands.png
      Two hands (no face visible) opening a deep navy rigid box with white tissue paper inside, an unlabeled glass skincare bottle visible, soft window daylight, editorial lifestyle.
F-07  assets/photo/food-martabak.png
      Indonesian martabak manis cut in pieces inside an open plain kraft box on a dark wooden table, warm moody light, gentle steam, appetizing, dark background.
F-08  assets/photo/food-coffee.png
      Two takeaway paper coffee cups (plain, unprinted) and a kraft paper bag with pastries on a café counter, warm morning light, shallow depth of field.
F-09  assets/photo/cosmetic-carton.png
      Minimal white folding cartons and an unlabeled glass serum bottle with a silver dropper on pale travertine stone, soft shadows, warm light.
F-10  assets/photo/ecommerce-shipping.png
      Stacked kraft mailer boxes ready to ship on a clean packing table with a tape dispenser and blank shipping labels, bright daylight, organized.
F-11  assets/photo/fashion-bag.png
      A deep navy paper shopping bag with rope handles next to neatly folded garments on a light oak bench, boutique interior softly blurred behind.
```

### Prompt B3 — Latar section & CTA (F-12 s.d. F-15)

```
Batch B3: same rules as batch B1 (desktop 16:9 + mobile 4:5 "-m"). These are background images; text will be placed on top, so keep them calm with low detail in the marked areas.

F-12  assets/photo/press-abstract.png
      Abstract close-up of printed carton sheets moving through steel rollers of an offset printing press, motion blur, cool navy and silver tones with one thin burnt-orange light streak, industrial mood, no people, no readable markings.
F-13  assets/photo/die-cut-abstract.png
      Close-up of a steel die-cutting rule pressing into kraft board, sharp detail on the blade edge, shallow depth of field, cinematic, dark surroundings.
F-14  assets/photo/warehouse-abstract.png
      Rows of neatly stacked plain kraft cartons on wooden pallets in a clean warehouse, soft volumetric light from high windows, no people, no signs or labels.
F-15  assets/photo/cta-bg.png
      Dark navy textured paper surface with a single kraft box corner entering the frame from the right edge, large empty space on the left two-thirds, subtle vignette.
```

---

## Prompt C — Tekstur (opsional)

```
Batch C: seamless tileable textures, square 1024x1024 or larger, flat even lighting, top-down orthographic, no shadows, no text. After generating, verify they tile: create a 2x2 tiled preview of each in assets/review/ and fix visible seams (offset + blend the seam) if needed.

T-01  assets/texture/kraft.png            natural brown kraft paper, subtle long fibers and tiny specks
T-02  assets/texture/corrugated-edge.png  corrugated cardboard cross-section edge, repeating flute waves, macro
T-03  assets/texture/paper-grain.png      very subtle warm grey uncoated paper grain, low contrast (page background)
T-04  assets/texture/navy-board.png       deep navy matte paperboard with a faint linen emboss pattern
T-05  assets/texture/greyboard.png        recycled grey chipboard with visible fibers
```

---

## Prompt Z — Optimasi untuk web (kirim setelah semua batch disetujui)

```
Optimize all approved images for the website using sharp (install it as a dev dependency if needed). Do not modify the master files.

1. PNG products (assets/png/*.png, transparent):
   - assets/png/web/<name>.webp at 1200x1200, quality 82, alpha kept
   - assets/png/web/<name>-600.webp at 600x600 (catalog thumbnails)
2. Mood photos (assets/photo/*.png and *-m.png):
   - desktop: assets/photo/web/<name>-2400.webp (2400 px wide if the master is large enough, otherwise master width), <name>-1200.webp
   - mobile:  assets/photo/web/<name>-m-1080.webp
   - quality 78; also produce .avif for the 1200 and mobile versions
   - generate a tiny blurred placeholder (24 px wide) as base64 for each photo and write all of them to assets/photo/web/placeholders.json
3. Textures: assets/texture/web/<name>.webp at 1024 px, quality 80.
4. Write assets/ASSETS.json listing every web file: id, path, width, height, bytes, alt text in Indonesian (short, descriptive).
5. Report a table of sizes. Targets: product webp < 150 KB, photo 2400 < 400 KB, photo 1200 < 180 KB, mobile < 200 KB. Re-encode anything over target with lower quality (not below 65).
```

---

## Ringkasan file yang dihasilkan

| Kelompok | ID | Folder master | Folder web |
|---|---|---|---|
| PNG produk | P-01 … P-16 | `assets/png/` | `assets/png/web/` |
| Foto suasana | F-01 … F-15 (+ versi `-m`) | `assets/photo/` | `assets/photo/web/` |
| Tekstur | T-01 … T-05 | `assets/texture/` | `assets/texture/web/` |
| Review | — | `assets/review/index.html`, `LOG.md` | — |
| Daftar aset | — | `assets/ASSETS.json` | — |

> P-01 s.d. P-05 nantinya bisa diganti render Blender (bagian 3 di `ASSET-PROMPTS.md`) agar bentuknya identik dengan box 3D di hero. Versi Codex ini tetap berguna untuk katalog dan mockup lebih awal.
