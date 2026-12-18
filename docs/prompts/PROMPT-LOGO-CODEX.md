# Prompt Codex — Redesign Logo Brispack

Cara pakai:
1. Buka Codex di folder project `BRISPACK`.
2. Pastikan logo lama ada di `assets/logo/reference/logo-lama.png` (sudah disiapkan).
3. Salin **Prompt Tahap 1 v2**, kirim. Tunggu Codex selesai, buka `assets/logo/concepts/index.html` di browser, pilih konsep (boleh juga gabungan, mis. "mark c1 + wordmark c8").
4. Salin **Prompt Tahap 2**, isi nomor konsep pilihan, kirim.
5. Salin **Prompt Tahap 3** untuk mockup presentasi (opsional, butuh fitur image generation).

Logo dikerjakan langsung sebagai **SVG (kode vektor)**, bukan gambar AI, supaya hasilnya presisi, simetris, ringan, dan langsung siap cetak/web. Wordmark memakai font open-source (lisensi SIL OFL, aman untuk logo komersial) yang diubah jadi path.

---

## Prompt Tahap 1 v2 — Eksplorasi ulang (gunakan ini)

> Versi pertama menghasilkan huruf kaku seperti font piksel ("S" terbaca "5", jadi "BRI5PACK"), enam konsep yang terlalu mirip, dan unsur kemasan yang hampir tidak terlihat. Prompt ini memperbaikinya: wordmark diambil dari font asli yang diubah jadi path, konsep wajib berbeda arah, dan Codex harus menilai serta merevisi hasilnya sendiri sebelum melapor.

```
You are a senior brand identity designer (packaging/industrial brands) who also writes precise SVG. This is a REDO of a failed first round, so read the feedback carefully.

CONTEXT
Brispack is an Indonesian custom packaging manufacturer: corrugated mailer boxes, rigid gift boxes, folding cartons, food boxes, paper bags. B2B + online shop. The website is premium and visual: midnight-navy hero (#0E1033), photorealistic kraft and navy boxes, editorial photography, burnt-orange accent only on buy buttons. The logo must look as premium as that site — think of the craft level of identities for Pentagram, Koto or Collins clients, not a free logo generator.

REFERENCE
- Old logo: assets/logo/reference/logo-lama.png (angular "BP" monogram, navy B + silver P joined by a diagonal fold; wordmark "BRIS PACK"). Keep its DNA: B+P monogram, navy/silver contrast, the idea of a fold.
- First-round concepts: assets/logo/concepts/ (review.png). Move them to assets/logo/concepts/v1/ before starting.

FEEDBACK ON ROUND 1 (all must be fixed)
1. Letterforms look like a pixel/stencil font: square bowls, notched corners. The "S" reads as the number "5", so the name reads "BRI5PACK". Unacceptable.
2. The six concepts are near-identical variations of the same blocky BP. No real exploration.
3. The packaging idea (fold, box, die-line) is barely visible; only the iso-box concept hinted at it, and that is the most promising direction.
4. Overall it feels cheap, not premium.

WORDMARK — USE A REAL TYPEFACE, CONVERTED TO PATHS
- Do NOT hand-draw the wordmark letters.
- Download open-licensed (SIL OFL) fonts from Google Fonts (github.com/google/fonts) into assets/logo/fonts/ and convert text to SVG paths with opentype.js or fontTools. Keep the font license file next to each font.
- Try these candidates and pick the best 2–3 per concept: Space Grotesk (Bold), Archivo (SemiBold/Bold, also SemiExpanded), Manrope (ExtraBold), Sora (SemiBold), Inter Tight (Bold), Unbounded (Medium), Familjen Grotesk (Bold).
- Uppercase "BRISPACK", one word. Manually kern pairs (R-I, I-S, S-P, P-A, A-C, C-K); tracking between +10 and +40 for uppercase.
- The S must be a real curved S. Every letter must be instantly readable at 14 px.
- At most ONE subtle custom detail in the wordmark (e.g. a diagonal fold cut on the K or a die-cut notch on the A), and only if it does not hurt legibility.

MONOGRAM / MARK — 8 GENUINELY DIFFERENT DIRECTIONS
Each concept must be clearly distinguishable from the others when shown at 64 px in black only. Curves ARE allowed (B and P bowls may be round or chamfered); do not force everything onto 45°.
  c1-iso-box        (develop round-1 concept 04) a B+P whose negative space forms a clean isometric box; refine proportions, make the box obvious.
  c2-iso-solid      an isometric cube built from three faces, where the faces/edges spell B and P (one face navy, one silver, one white/negative).
  c3-folded-ribbon  a single strip of board folding through 90°/180° turns that draws a continuous "BP" — like a folded paper band.
  c4-tuck-flap      a P whose bowl is a box lid opening on a hinge (tuck flap), B as the box body; reads as "an opening box" and as "BP".
  c5-dieline        letters drawn with die-line language: solid panels + dashed crease lines; a minimal, technical, precise mark.
  c6-corner-seal    a compact square badge: a box corner seen from above with an inward fold forming a "B"; works as a stamp/emboss.
  c7-refined-old    a faithful modernization of the old angular BP (keep the blade-like diagonal), clean and balanced — the "safe" option.
  c8-wordmark-only  strong wordmark with no symbol; the one custom detail in the letters carries the packaging idea.

CONSTRAINTS FOR ALL
- Flat vector: solid fills only, no gradients, filters, shadows, bevels, metallic effects, <text> or <image>. Convert strokes to filled paths in final SVGs.
- Colors: navy #1C2161, silver #A9AFB8 (white allowed as negative space). No orange in the logo.
- Must work: one color, reversed white on navy, 16 px favicon (mark only), blind emboss / silver foil on a box lid.
- Mark and wordmark balanced: wordmark cap height ≈ 45–55% of mark height in the horizontal lockup.

PROCESS (follow in order)
1. Write assets/logo/concepts/NOTES.md: what failed in round 1, then a short brief.
2. Sketch each direction as SVG. Render ALL of them (Playwright or another headless browser) and LOOK at the renders.
3. Self-critique each concept against this checklist and write the scores (1–5) in NOTES.md:
   legibility of "BRISPACK" at 14 px · recognisable as B+P · packaging idea visible · distinct from the other concepts · premium feel · works in one color · works at 16 px.
4. Revise every concept that scores below 4 on any point, re-render, re-score. Do at least one full revision pass. Drop and replace any concept that still looks like a pixel/stencil font.
5. Legibility test: render the wordmark of every concept at 14 px and 24 px; if a text-recognition tool (e.g. tesseract) is available, run it and confirm it reads "BRISPACK" (not BRI5PACK). Record the result.

DELIVERABLES
- assets/logo/concepts/c1-iso-box.svg … c8-wordmark-only.svg (horizontal lockup: mark + wordmark; c8 wordmark only). Each < 10 KB, tight viewBox.
- assets/logo/concepts/index.html — review sheet, no external assets. For each concept, one card showing:
  a) full color on white  b) white on navy #1C2161  c) one-color navy on #EEECE8  d) mark at 128, 64, 32 and 16 px
  e) the mark on a kraft square #B98A5A (box lid)  f) the mark on assets/png/mailer-navy-closed.png in silver (#C9CDD3), placed on the lid in perspective if possible, otherwise flat
  g) the self-critique scores
  Plus a final row comparing all 8 marks in black at 48 px side by side (to prove they are different).
- assets/logo/concepts/review.png — the sheet rendered at 1800 px wide.
- assets/logo/concepts/NOTES.md — brief, rationale (2–3 lines per concept), scores before/after revision, legibility test results, fonts used and their licenses.

STOP after this. Show me review.png and list the 8 concepts with one line each, plus your own top-3 recommendation and why. Do not create final logo files yet.
```

---

<details>
<summary>Prompt Tahap 1 versi lama (arsip, jangan dipakai)</summary>

**Prompt Tahap 1 — Eksplorasi 6 konsep (v1)**

```
You are a senior brand identity designer who also writes precise hand-coded SVG.

CONTEXT
Brispack is an Indonesian custom packaging manufacturer (corrugated mailer boxes, rigid gift boxes, folding cartons, food boxes, paper bags). It sells B2B and online (shop with checkout). The new website is premium and visual: dark midnight-navy hero, 3D rotating kraft boxes, editorial photography, burnt-orange accent only on buy buttons.

REFERENCE
Look at assets/logo/reference/logo-lama.png (the current logo). Analyse it first and write the analysis in assets/logo/concepts/NOTES.md:
- It is an angular "BP" monogram: the "B" is deep navy with sharp faceted cuts, the "P" is silver, and a diagonal blade-like fold joins them in the middle, like folded paperboard.
- Wordmark "BRIS PACK" below: "BRIS" navy, "PACK" silver, bold sans-serif.
- Problems to fix: fake metallic 3D/emboss effects, gradients and shadows; illegible at small sizes; cannot be printed in one color, embossed or hot-stamped; the B shape reads closer to an "E"/"3"; uneven angles; wordmark spacing "BRIS PACK" is inconsistent.

GOAL
Redesign the logo. Keep the DNA (angular BP monogram, navy + silver contrast, diagonal fold), but make it a modern, flat, geometric mark that clearly feels like PACKAGING (folded board, die-cut lines, a box net, an isometric box corner).

CONSTRAINTS
- Flat vector only: solid fills, no gradients, no shadows, no bevels, no metallic effects, no strokes on the final mark (convert to filled paths).
- Geometry: straight segments on a 4-unit grid, only 0°, 45° and 90° angles (30°/60° allowed only for an isometric concept). Consistent corner cuts.
- Must read clearly as "BP" (the B must not look like an E or 3).
- Must work: in one color, reversed white on navy, at 16 px favicon, and as a blind emboss / silver foil stamp on a box lid.
- Colors: navy #1C2161 and silver #A9AFB8 only (orange #E2551F is NOT used in the logo).
- Wordmark: "BRISPACK" as one word (optionally with "BRIS" navy and "PACK" a lighter tone), uppercase, bold geometric sans-serif, slightly condensed, even letter-spacing. Draw the letters as paths (do not depend on an installed font). Fonts you may imitate for proportions: Space Grotesk, Archivo, Barlow Semi Condensed.

DELIVERABLES (create these files)
1. assets/logo/concepts/NOTES.md — analysis of the old logo and a 2–3 line rationale per concept.
2. Six concepts, each as its own SVG with mark + wordmark, viewBox tight to the artwork:
   assets/logo/concepts/c1-refined.svg      — faithful refinement of the current BP mark: same idea, clean geometry, flat.
   assets/logo/concepts/c2-fold.svg         — B and P formed by panels of a folded board; fold lines are thin negative gaps.
   assets/logo/concepts/c3-dieline.svg      — B and P drawn as an unfolded box net (die-line); one flap folded diagonally.
   assets/logo/concepts/c4-iso-box.svg      — negative space inside the BP forms an isometric closed box.
   assets/logo/concepts/c5-corner.svg       — compact square mark: a box corner / tuck flap that reads as "BP".
   assets/logo/concepts/c6-wordmark.svg     — wordmark-only "BRISPACK" with one die-cut corner detail on a letter (e.g. K or A).
3. assets/logo/concepts/index.html — a review sheet (no external assets) that shows every concept in a grid, each in 4 versions:
   a) full color on white  b) all white on navy #1C2161  c) one color navy on #EEECE8  d) mark only at 64 px, 32 px and 16 px
   plus a row showing each mark on a simple flat kraft-colored (#B98A5A) square, simulating a box lid.
   Label each concept with its number and name.
4. Render the review sheet to assets/logo/concepts/review.png (1600 px wide) with Playwright or any headless browser available, so it can be previewed without opening the HTML.

QUALITY CHECK (do this before finishing, and fix problems you find)
- Open/render every SVG and confirm it displays correctly and matches its description.
- No gradients, filters, <image>, <text> or strokes in the final marks.
- Each SVG < 8 KB, no transforms on paths, no hidden or empty elements.
- At 16 px the mark is still recognizable (no details thinner than 1.5 px at 32 px size).

STOP after Tahap 1 and list the six concepts with a one-line description each. Do not create final files yet; I will choose one concept.
```

</details>

---

## Prompt Tahap 2 — Finalisasi konsep terpilih

Ganti `cX` dengan nomor konsep pilihan, dan tulis revisi di bagian REVISIONS (hapus jika tidak ada).

```
I choose concept cX from assets/logo/concepts/ (or a combination, e.g. "mark from c1 + wordmark from c8").

REVISIONS
- (contoh) make the fold gap slightly wider
- (contoh) wordmark a bit lighter weight

Finalize it as the official Brispack logo system.

1. Refine the geometry: optical balance between B and P, consistent corner cuts, align to a 4-unit grid, optically centered.
2. Build the wordmark "BRISPACK" as paths from the same open-licensed font used in the chosen concept (keep the font and its OFL license in assets/logo/fonts/); fine-tune kerning manually (especially R-I, I-S, S-P, A-C, C-K). Re-run the 14 px legibility test.
3. Create these SVG files in assets/logo/ (tight viewBox, colors via fill attributes, no transforms, each < 6 KB):
   logo-horizontal.svg       mark left + wordmark right (for the website header)
   logo-stacked.svg          mark above wordmark
   logo-mark.svg             mark only
   logo-mono-navy.svg        horizontal, all #1C2161
   logo-mono-white.svg       horizontal, all #FFFFFF (for dark backgrounds)
   logo-mark-white.svg       mark only, white
   favicon.svg               mark simplified for 16 px (thicker gaps), navy on transparent; must also look right in browser dark mode
4. Export PNGs (transparent) with a headless browser or sharp:
   logo-mark-2048.png, logo-horizontal-2048.png (2048 px wide), logo-mono-white-2048.png,
   favicon-32.png, apple-touch-icon-180.png (navy background, white mark, 20% padding), icon-192.png, icon-512.png (same style as apple icon)
5. Write assets/logo/BRAND.md (Indonesian language):
   - clear-space rule (minimum space = height of the P bowl), minimum size (mark 16 px, horizontal logo 96 px wide)
   - colors: navy #1C2161, midnight #0E1033, silver #A9AFB8, kraft #B98A5A, paper #EEECE8, orange accent #E2551F (buttons only, never in the logo)
   - do / don't list (no stretching, no recolor, no shadows/gradients, no placing on busy photos without a navy overlay)
   - which file to use where (website header, favicon, invoice/PDF, box emboss, hot-stamp foil, WhatsApp profile picture)
6. Create assets/logo/preview.html showing all files on light, dark and kraft backgrounds, plus the favicon at real size inside a fake browser tab, and render it to assets/logo/preview.png.

QUALITY CHECK: render every file and visually verify; confirm no <text>, gradients, filters, strokes or raster inside SVGs; list final file sizes. Then summarize what was created.
```

---

## Prompt Tahap 3 — Mockup presentasi (opsional)

Butuh fitur pembuatan gambar (image generation) di Codex/ChatGPT. Lampirkan `assets/logo/logo-mark-2048.png`.

```
Using the attached BRISPACK logo exactly as provided (do not redraw, distort or recolor it), create 4 photorealistic brand mockups, 2048x1536 each, no other text or logos:
1. Logo blind-debossed on the lid of a natural kraft corrugated mailer box, soft studio light, warm grey background, 3/4 view.
2. Logo hot-stamped in silver foil on a matte deep-navy (#1C2161) rigid gift box, dramatic rim light, dark background.
3. Logo printed white on a navy paper shopping bag with rope handles, boutique setting, shallow depth of field.
4. Logo in navy on a white folding carton next to a stack of kraft boxes on a packing table, bright daylight.
Save as assets/logo/mockups/mockup-1-kraft.webp, mockup-2-foil.webp, mockup-3-bag.webp, mockup-4-carton.webp.
```

---

## Setelah logo selesai

- Lanjut ke `docs/prompts/ASSET-PROMPTS.md`: bagian 3 (Blender MCP) memakai `assets/logo/logo-mark-2048.png` untuk tutup box.
- Sebelum dipakai resmi/didaftarkan merek, cek kemiripan di PDKI: https://pdki-indonesia.dgip.go.id
