# Prompt 3D Box Brispack — Codex + Blender MCP

Dokumen ini berisi konsep dan prompt untuk membuat box 3D hero website dengan logo C2 (Iso Solid). Codex yang mengerjakan, tersambung ke Blender lewat MCP resmi Blender Lab (`mcp_servers.blender` di `~/.codex/config.toml`, Blender 5.2).

Dokumen ini menggantikan bagian 3 di [ASSET-PROMPTS.md](ASSET-PROMPTS.md) untuk box hero. Bagian 3 lama tetap ada sebagai referensi varian lain.

---

## 0. Cara pakai

1. Buka Blender 5.2, aktifkan add-on **MCP** (Blender Lab), lalu klik Connect.
2. Buka Codex di folder `BRISPACK`.
3. Kirim **Prompt 0** dulu. Isinya aturan sesi, jadi cukup sekali.
4. Kirim prompt **B-01 sampai B-12 satu per satu**. Jangan digabung. Model 3D lewat MCP jauh lebih rapi kalau dibangun bertahap dan dicek di tiap tahap.
5. Setiap tahap diakhiri gambar cek dan baris di `assets/3d/LOG.md`. Lanjut ke tahap berikutnya hanya kalau gambarnya sudah benar.
6. Kalau ada tahap yang rusak, minta: *"Buka lagi `assets/3d/box-mailer.blend` versi terakhir yang benar, lalu ulangi tahap ini."*
7. Ada tiga titik **STOP**: B-04, B-07, dan B-09. Di titik ini Codex berhenti dan menunggu Anda. Kirim gambar ceknya ke saya kalau ingin dinilai dulu.

### Tool MCP yang dipakai Codex

| Tool | Untuk |
|---|---|
| `execute_blender_code` | Semua pembuatan objek, material, animasi, dan setting di Blender yang sedang terbuka |
| `get_screenshot_of_area_as_image` | Melihat viewport 3D untuk cek cepat |
| `render_thumbnail_to_path` | Render kecil berkualitas rendah untuk cek komposisi |
| `render_viewport_to_path` | Render still dengan setting final |
| `execute_blender_code_for_cli` | Pekerjaan berat di Blender background (render still besar) |
| `search_api_docs`, `get_python_api_docs` | Mengecek nama API Blender 5.2 sebelum menulis kode, supaya tidak menebak |
| `get_objects_summary`, `get_blendfile_summary_missing_files` | Cek struktur scene dan file tekstur yang hilang |

Render animasi 150 frame **tidak** dijalankan lewat MCP karena bisa timeout. Codex menyiapkan semua setting, lalu render dijalankan sebagai perintah terminal di background (B-10) atau dari Blender: **Render → Render Animation**.

---

## 1. Konsep: "Dari kotak jadi pola datar"

### Ide besar

Logo C2 adalah **kotak isometrik** dengan huruf B dan P di dua sisinya. Hero website memakai ide yang sama dalam bentuk nyata: sebuah mailer box kraft Brispack yang, saat halaman di-scroll, **berputar, dibuka, lalu dibongkar sampai menjadi pola datar (dieline)**.

Pesan yang ingin disampaikan ke pembeli: *"Kami tidak sekadar menjual box. Kami membuatnya dari lembar datar di pabrik sendiri."* Cerita ini cocok dengan profil pabrik di bawah hero.

Pose pembuka sengaja dibuat **mirip sudut logo**: box dilihat dari atas pada sudut isometrik, sehingga siluet box nyata menggemakan simbol C2. Ini detail yang tidak langsung disadari orang, tetapi membuat logo dan hero terasa satu keluarga.

### Alur scroll (150 frame, diputar maju-mundur mengikuti scroll)

Ketiga bagian di bawah sesuai dengan tiga chip langkah di hero mockup.

| Frame | Bagian | Yang terjadi | Kamera |
|---|---|---|---|
| 1–50 | **Kotak jadi** | Box tertutup, logo C2 di tutup terlihat jelas. Box berputar pelan sekitar 45° sehingga logo kecil di dinding depan juga terlihat. | Sudut isometrik sekitar 30° dari atas, lensa 85 mm, sangat sedikit maju |
| 50–100 | **Dibuka** | 50–62: lidah tuck depan terlepas. 62–90: tutup membuka sampai sekitar 110°, memperlihatkan bagian dalam yang dicetak navy dengan pola simbol kecil. 90–100: diam sejenak. | Naik sedikit agar bagian dalam terlihat |
| 100–150 | **Pola datar** | 100–112: tutup turun sampai rata. 106–122: telinga dinding samping keluar. 112–136: keempat dinding rebah. 136–150: lembar datar diam, garis lipatan (crease) terlihat halus. | Mundur dan naik sampai sekitar 60° dari atas supaya seluruh dieline masuk bingkai |

Aturan gerak:
- Semua gerakan memakai **ease in/out**. Tidak boleh ada gerak linear yang kaku atau lompatan antar-frame.
- Box selalu berada di tengah, dengan ruang kosong minimal 8% di setiap sisi pada setiap frame.
- Karena animasi diputar mengikuti scroll, **setiap frame harus enak dilihat** jika berhenti di situ. Hindari frame dengan panel yang saling tembus.

### Arah visual

- **Latar transparan**. Website sudah punya latar navy midnight dengan cahaya oranye di belakang box. Bayangan box tetap ikut, lewat shadow catcher.
- **Cahaya studio premium**: key light lembut dari kiri depan, rim light dingin dari kanan belakang supaya tepi karton berkilau tipis, dan aksen oranye #E2551F tipis di belakang. Oranye hanya ada di cahaya, **tidak pernah di logo atau box**.
- **Bahan nyata**: karton gelombang E-flute 3 mm. Serat kraft halus, gelombang flute terlihat di tepi potongan, dan tepi potongan sedikit lebih gelap.

### Penempatan logo (mengikuti [BRAND.md](../../assets/logo/BRAND.md))

| Posisi | Berkas | Cetak | Ukuran |
|---|---|---|---|
| Atas tutup, tengah | `logo-mono-navy.svg` (horizontal) | Flexo 1 warna navy #1C2161 di atas kraft | Lebar 150 mm |
| Dinding depan, tengah | `logo-mark.svg` versi navy satu warna | Flexo navy | Tinggi 28 mm |
| Bagian dalam (tutup dan dasar) | Latar navy penuh + pola `logo-mark-white.svg` kecil berulang | Cetak dalam 1 warna | Simbol 14 mm, jarak 40 mm, opasitas 18% |

Alasannya:
- Di atas kraft, logo dua warna akan membuat sisi P yang silver kurang kontras. Box corrugated juga umumnya dicetak flexo satu warna. BRAND.md sendiri meminta versi navy di atas kraft.
- Ruang kosong di sekitar logo minimal 44/120 dari tinggi simbol, sesuai BRAND.md.
- Logo **tidak boleh** diberi bayangan palsu, gradasi, diregangkan, atau diganti warnanya. Efek cahaya hanya datang dari render.

### Hasil yang dibutuhkan website

| Berkas | Isi |
|---|---|
| `assets/3d/render/seq/box_0001.png` … `box_0150.png` | Urutan utama, 1600×1600 RGBA |
| `assets/3d/render/stills/hero-closed.png` | Frame 25, 2400×2400, untuk poster dan mode reduced-motion |
| `assets/3d/render/stills/hero-open.png` | Frame 90, 2400×2400 |
| `assets/3d/render/stills/hero-dieline.png` | Frame 150, 2400×2400 |
| `assets/3d/render/stills/hero-navy-foil.png` | Varian navy dengan foil silver, 2400×2400 |
| `assets/3d/export/box.glb` | Model tertutup, untuk viewer 3D di masa depan |
| `assets/3d/seq/` dan `assets/3d/seq-m/` | WebP siap web (B-12) |

---

## 2. Spesifikasi teknis

| Hal | Nilai |
|---|---|
| Model | Mailer box FEFCO 0427 (roll-end tuck-top) |
| Ukuran dalam | 250 × 180 × 80 mm |
| Tebal karton | 3 mm (E-flute) |
| Satuan scene | Metric, Unit Scale 0.001, Millimeters |
| Mesin render | Cycles, GPU Metal, 192 sampel, adaptive threshold 0.01, denoise OpenImageDenoise, **seed tetap** (tidak dianimasikan) supaya tidak berkedip saat di-scroll |
| Warna | AgX, look Medium High Contrast |
| Film | Transparent ON, ditambah shadow catcher |
| Resolusi | 1600×1600 untuk urutan, 2400×2400 untuk still |
| Frame | 1–150, 30 fps |
| File kerja | `assets/3d/box-mailer.blend`, dengan salinan per tahap di `assets/3d/versions/` |

Palet:
- Navy #1C2161
- Midnight #0E1033
- Silver #A9AFB8
- Kraft #B98A5A
- Paper #EEECE8
- Oranye #E2551F, hanya untuk cahaya aksen

---

## 3. Prompt

### Prompt 0 — Aturan sesi (kirim pertama, sekali saja)

```
You are building a 3D packaging hero for the BRISPACK website in Blender 5.2, through the Blender MCP server (tools: execute_blender_code, get_screenshot_of_area_as_image, render_thumbnail_to_path, render_viewport_to_path, execute_blender_code_for_cli, search_api_docs, get_python_api_docs, get_objects_summary, get_blendfile_summary_missing_files).

Read these files first and follow them:
- docs/prompts/PROMPT-3D-BLENDER-CODEX.md (sections 1 and 2: concept, storyboard, logo placement, specs)
- assets/logo/BRAND.md (logo rules: never stretch, recolor, add shadows/gradients; keep clear space)

Session rules:
1. Work ONE stage per message (B-01 … B-12). Do not start the next stage until I send it.
2. Before writing Blender Python for anything you are not sure about in Blender 5.2, check the API with search_api_docs / get_python_api_docs. Do not guess deprecated 2.x/3.x APIs.
3. Keep each execute_blender_code call small and focused (one task per call), so errors are easy to see and fix.
4. Name everything clearly (objects, materials, collections). No "Cube.001".
5. After every stage:
   a. take a viewport screenshot and/or render_thumbnail_to_path into assets/3d/review/<stage>-<n>.png,
   b. look at it yourself and fix anything wrong (clipping panels, gaps > 1 mm, logo distorted or mirrored, wrong colors) before reporting,
   c. save the file to assets/3d/box-mailer.blend AND a copy to assets/3d/versions/<stage>.blend,
   d. append a short entry to assets/3d/LOG.md: stage, what was done, what you checked, any open issue.
6. Never render the 150-frame animation through MCP (it will time out). Only stills and thumbnails.
7. Orange #E2551F is allowed ONLY as light color. Never on the box, never on the logo.
8. Do not edit anything outside assets/3d/ except where a stage says so.
9. At the end of each stage, reply with: what you did, the review image paths, and any decision you need from me.

Reply "ready" with a one-paragraph summary of the concept in your own words, and confirm Blender is connected (report Blender version and the open file path).
```

### B-01 — Siapkan tekstur logo dari SVG

Blender tidak bisa memakai SVG langsung sebagai tekstur, jadi Codex membuat PNG mask beresolusi tinggi lebih dulu. Ini satu-satunya tahap yang dikerjakan di luar Blender.

```
Stage B-01 (outside Blender): prepare high-resolution logo textures from the final SVGs in assets/logo/.

Create assets/3d/tex/ with these PNGs (straight alpha, sRGB, logo exactly as the SVG, no padding change, no blur):
- lid-logo-navy.png  : from logo-mono-navy.svg, 4096 px wide, navy #1C2161 on transparent.
- front-mark-navy.png: from logo-mark.svg recolored to ONE color navy #1C2161 (both B and P faces navy, because flexo prints one color), 2048 px tall, transparent.
- mark-white.png     : from logo-mark-white.svg, 1024 px tall, white on transparent.
- inside-pattern.png : seamless tile 2048x2048, background navy #1C2161, mark-white repeated in a staggered grid so that at the real print scale the mark is 14 mm tall with 40 mm spacing (tile = 80x80 mm). Mark opacity 18%.
- foil-mask.png      : from logo-mono-white.svg, 4096 px wide, white on transparent (for the navy foil variant).

Use whatever converter is available (rsvg-convert, cairosvg, sharp, or Inkscape CLI); check which exists first. Preserve aspect ratio exactly.
Verify each PNG: dimensions, alpha corners = 0, and make a contact sheet assets/3d/review/B-01-textures.png on a mid-grey background so white items are visible.
Log in assets/3d/LOG.md.
```

### B-02 — Scene

```
Stage B-02: set up a clean scene in the connected Blender.

- Delete the default cube, camera and light.
- Units: Metric, Unit Scale 0.001, Length Millimeters.
- Render: Cycles, device GPU (Metal) if available, 192 samples, adaptive threshold 0.01, denoise ON (OpenImageDenoise), seed fixed and NOT animated.
- Color management: AgX, look "Medium High Contrast".
- Film Transparent ON. Resolution 1600x1600, frames 1–150, 30 fps.
- Collections: "Box", "Print" (decal helpers if any), "Lights", "Camera", "Stage" (shadow catcher), "Variants".
- Add a ground plane 2000x2000 mm in "Stage", mark it as Shadow Catcher (Object properties > Visibility > Shadow Catcher).
Screenshot the viewport and report the settings you set, read back from the scene (not from memory).
```

### B-03 — Bangun box dari pola datar

```
Stage B-03: build the FEFCO 0427 mailer box as a FLAT die-line in the "Box" collection.

Inside size 250 (L) x 180 (W) x 80 (H) mm, board 3 mm.
Panels, each a SEPARATE object with real 3 mm thickness (Solidify, even thickness), lying flat on the ground (z = 0):
- Base (250x180) in the center.
- Wall_Front and Wall_Back (250x80) on the long edges.
- Wall_L and Wall_R (180x80) on the short edges, each with a double-wall inner panel Wall_L_In / Wall_R_In (180x77) and two locking ears Ear_L1, Ear_L2, Ear_R1, Ear_R2 (about 75x60, trapezoid).
- Lid (256x186) attached to Wall_Back's free edge.
- Lid_Front (256x80 short front panel of the lid) and Lid_Tuck (256x25 tuck flap with rounded corners) attached to the Lid front edge.
- Dust_L and Dust_R (180x75 trapezoid dust flaps) on the lid sides.
Leave 1 mm gaps at fold lines. Bevel cut edges 0.3 mm (2 segments). Add a subtle crease groove (0.4 mm deep, 1.5 mm wide) along every fold line on the outer face.
Use real dimensions, then take a top-down orthographic screenshot showing the whole die-line with labels if possible (or list each object with its dimensions read back from Blender).
```

### B-04 — Engsel lipatan (STOP setelah tahap ini)

```
Stage B-04: make the box fold like real cardboard.

- Put each panel's origin exactly on its fold line (the edge it shares with its parent).
- Parent chain: Walls -> Base; Wall_L_In -> Wall_L, Wall_R_In -> Wall_R; Ears -> their wall; Lid -> Wall_Back; Lid_Front -> Lid; Lid_Tuck -> Lid_Front; Dust flaps -> Lid.
- Add a custom property / driver-free setup so each panel folds by rotating around ONE local axis only.
- Test pose "closed": walls 90° up, ears folded inward inside the side walls, inner side walls folded over, lid closed, lid front down, tuck flap tucked inside the front wall. No intersecting geometry; gaps <= 1 mm.
- Save the test pose as a Pose Library / or record exact rotation values in LOG.md, then reset to flat.

Render render_thumbnail_to_path of the CLOSED test pose from a 3/4 view into assets/3d/review/B-04-closed.png and the FLAT pose top-down into assets/3d/review/B-04-flat.png.
STOP here and wait for my approval.
```

### B-05 — Material karton dan cetak logo

```
Stage B-05: materials and logo printing.

Materials (Principled BSDF):
- "Kraft_Outer": base #B98A5A, roughness 0.85, paper fibre bump (Noise scale ~400 + Voronoi fine, strength 0.04), very slight color variation (±3%) so it is not flat CG brown.
- "Kraft_Edge": for the thin cut side faces only: darker kraft #8E6A45 with a corrugated flute pattern (wave bands ~3.5 mm apart) as bump + slight color stripes, so the E-flute is visible at the edges.
- "Inside_Print": navy #1C2161 with assets/3d/tex/inside-pattern.png tiled at real scale (80x80 mm per tile), roughness 0.7. Apply to the INNER faces of Base, walls and lid.

Logo printing (flexo look, ink sits in the paper, not a sticker):
- Lid top: assets/3d/tex/lid-logo-navy.png centered, 150 mm wide, aspect preserved, readable (not mirrored) when the box is closed and seen from the front. Mix into Kraft_Outer with the PNG alpha; ink roughness 0.75, ink slightly picks up the paper bump (ink not perfectly flat), tiny 0.2 mm ink spread is fine but no blur.
- Wall_Front outside: assets/3d/tex/front-mark-navy.png centered, 28 mm tall.
UV-unwrap the relevant faces so the printed size is exact in mm. Never stretch the logo.

Checks: render_thumbnail_to_path close-ups into assets/3d/review/B-05-lid.png (top view of lid, closed pose) and B-05-front.png; compare the logo shape to assets/logo/logo-mono-navy.svg and confirm it is not mirrored, stretched or blurred. Also a 3/4 view of the closed box with an open lid preview to see the inside print: B-05-inside.png.
```

### B-06 — Cahaya, kamera, dan bayangan

```
Stage B-06: lighting and camera for a premium product hero (transparent background, the website puts a midnight-navy background with a soft orange glow behind it).

Lights (collection "Lights"):
- Key: large Area light (soft) front-left, slightly warm white (~5200 K).
- Rim: Area light behind-right, cool white (~7000 K), strong enough to draw a thin bright line along the box edges and the flute edges.
- Accent: small Area light behind and below the box, color #E2551F, low power — only a faint warm kick on the back edges. Never visible as orange on the front faces or the logo.
- Fill: low-power Area light front-right so the shadow side of the box stays readable (navy logo on the shadow side must stay legible).
- Optional: a neutral studio HDRI (Poly Haven, CC0) at low strength for reflections only, background not visible (film is transparent).

Camera "CAM_Hero": 85 mm lens, looking at the box from above at about 30° elevation and 45° yaw, so the closed box reads like the isometric BRISPACK mark. Shadow catcher catches a soft contact shadow + a softer long shadow.

Render one Cycles still (800x800, real settings) of the CLOSED pose into assets/3d/review/B-06-light.png and show me. Then give me two quick alternatives of the key light angle (B-06-alt1.png, B-06-alt2.png) at 600px thumbnails so I can pick.
```

### B-07 — Animasi (STOP setelah tahap ini)

```
Stage B-07: animate frames 1–150 following the storyboard in docs/prompts/PROMPT-3D-BLENDER-CODEX.md section 1.

Box / panels:
- 1–50 "Kotak jadi": closed box. The whole box rotates smoothly about Z by about +45° total, with a tiny lift and settle (max 6 mm). Lid logo always readable.
- 50–62: Lid_Tuck pulls out of the front wall.
- 62–90: Lid opens to ~110°, Lid_Front and tuck follow naturally. The navy inside print becomes visible.
- 90–100: hold (very slight drift only).
- 100–112: Lid continues to flat (180°, lying on the ground behind the box).
- 106–122: inner side walls and ears unfold outward.
- 112–136: all four walls fold down to flat, staggered by ~4 frames each (back, left, right, front).
- 136–150: flat die-line rests; crease lines catch the light.
Camera "CAM_Hero": 1–100 slow orbit and rise from ~30° to ~38° elevation; 100–150 pull back and rise to ~60° elevation so the whole flat die-line fits.

Rules:
- All keys use ease in/out (Bezier, no linear segments, no overshoot that makes panels pass through each other).
- On EVERY frame the box/die-line stays centred with at least 8% margin on all sides of the 1600x1600 frame. Check frames 1, 25, 50, 62, 75, 90, 100, 112, 125, 136, 150.
- No panel intersects another panel on any frame.

Output: render_thumbnail_to_path for those 11 frames into assets/3d/review/B-07-fXXX.png, plus one contact sheet B-07-sheet.png (frames in a grid with frame numbers).
STOP here and wait for my approval.
```

### B-08 — Uji kedip dan kehalusan

```
Stage B-08: quality check before the long render.

1. Render frames 48, 49, 50, 51 at 800x800 with the FINAL Cycles settings into assets/3d/review/B-08-f048.png … f051.png. Compare them: noise/denoise pattern must not flicker between consecutive frames (seed fixed). If it flickers, raise samples or adjust the denoiser and re-test.
2. Measure render time per frame at 1600x1600 for frame 75 and estimate total time for 150 frames. Report it.
3. Check alpha: corners fully transparent; the shadow catcher shadow is semi-transparent (not black box, not white halo).
4. Run get_blendfile_summary_missing_files: no missing textures. Make all texture paths relative.
Log results in assets/3d/LOG.md.
```

### B-09 — Still resolusi tinggi dan varian navy foil (STOP setelah tahap ini)

```
Stage B-09: high-resolution stills.

Using execute_blender_code_for_cli on a saved copy of the file (so the UI does not freeze), render at 2400x2400 with final settings:
- frame 25  -> assets/3d/render/stills/hero-closed.png
- frame 90  -> assets/3d/render/stills/hero-open.png
- frame 150 -> assets/3d/render/stills/hero-dieline.png

Navy foil variant (collection "Variants", do not break the kraft version; use a material switch or a duplicate file assets/3d/box-mailer-navy.blend):
- Outer board "Navy_Board": #1C2161, roughness 0.6, same fibre bump but weaker.
- Lid top: hot-stamp silver foil using assets/3d/tex/foil-mask.png, 150 mm wide: metallic 1.0, roughness 0.22, color #C9CDD3, foil very slightly debossed (0.15 mm) so it catches the rim light.
- Front mark: blind deboss (no ink), mark-white.png as mask for a 0.3 mm deboss.
- Render frame 25 at 2400x2400 -> assets/3d/render/stills/hero-navy-foil.png

Make a 2x2 contact sheet assets/3d/review/B-09-stills.png.
STOP here and wait for my approval.
```

### B-10 — Siapkan dan jalankan render urutan

```
Stage B-10: render the 150-frame sequence in the background, NOT through MCP.

1. In the connected Blender, set output path to //render/seq/box_#### (relative to assets/3d/), format PNG, RGBA, 8-bit, compression 15, resolution 1600x1600 at 100%, frames 1–150, and save the file.
2. Then, from your shell (not MCP), start the render in the background so it survives long render times:
   /Applications/Blender.app/Contents/MacOS/Blender -b assets/3d/box-mailer.blend -a
   Write its output to assets/3d/render/render.log.
3. Tell me the estimated finish time from B-08 and how to check progress (count files in assets/3d/render/seq/).
Do not do anything else until the render has finished. When it finishes, verify 150 files exist, all 1600x1600 RGBA, none empty, and report.
```

> Kalau lebih nyaman, render juga bisa dijalankan sendiri dari Blender: **Render → Render Animation** (Ctrl+F12) setelah langkah 1.

### B-11 — Export GLB

```
Stage B-11: export glTF for a future web 3D viewer.

- assets/3d/export/box.glb: closed pose (frame 25), transforms applied, only the "Box" collection, materials baked so it looks right in a web viewer (bake the Kraft_Outer + logo print into one 2048 base-color texture, normal map 1024 for flute/fibre, inside print as its own 1024 texture). No lights, no camera, no shadow catcher. Y-up.
- assets/3d/export/box-flat.glb: the flat die-line pose (frame 150), same textures.
Keep each under 3 MB. Report sizes, triangle count, and render a thumbnail of the GLB re-imported into a fresh scene to confirm it looks the same: assets/3d/review/B-11-glb.png.
```

### B-12 — Optimasi untuk website

```
Stage B-12 (outside Blender): make the sequence web-ready.

Write scripts/optimize-3d.mjs (Node + sharp; install sharp locally if missing) that:
- converts assets/3d/render/seq/box_0001.png … box_0150.png into assets/3d/seq/box_001.webp … box_150.webp at 1200x1200, quality 78, alpha kept (alphaQuality 90);
- makes a mobile set assets/3d/seq-m/box_001.webp … at 720x720, quality 72;
- converts the 4 stills in assets/3d/render/stills/ to WebP at 1600 px (and 2400 px copies) in assets/3d/stills/;
- writes assets/3d/seq/manifest.json: { frames: 150, width, height, desktopPath, mobilePath, totalBytesDesktop, totalBytesMobile, segments: { closed:[1,50], open:[50,100], flat:[100,150] } }.
Targets: desktop set < 7 MB total, mobile set < 2.5 MB total. If over, lower quality in steps of 4 and report what you chose.
Optionally run gltf-transform (meshopt + webp textures) on assets/3d/export/box.glb -> assets/3d/box.glb, target < 1.5 MB.
Report sizes and make assets/3d/review/B-12-web.png: frames 1, 50, 100, 150 from the WebP set on a #0E1033 background, to check edges have no white halo.
```

---

## 4. Checklist sebelum dikirim ke website

- [ ] Logo di tutup terbaca, tidak terbalik, tidak meregang, dan warnanya navy #1C2161 (B-05)
- [ ] Tidak ada panel yang saling tembus di frame mana pun (B-07)
- [ ] Box selalu di tengah, ruang tepi minimal 8% (B-07)
- [ ] Tidak berkedip antar-frame (B-08)
- [ ] Sudut gambar transparan, bayangan semi-transparan, tidak ada halo putih di atas latar navy (B-08, B-12)
- [ ] Oranye hanya muncul sebagai cahaya tipis di belakang (B-06)
- [ ] 150 frame lengkap (B-10)
- [ ] Ukuran web: desktop di bawah 7 MB, HP di bawah 2,5 MB (B-12)

## 5. Setelah selesai

Kirim ke saya `assets/3d/review/B-12-web.png` dan `manifest.json`. Saya akan memasang urutan frame ini di hero mockup, menggantikan tiga PNG yang sekarang:
- Gambar digambar di `<canvas>` dan diputar mengikuti posisi scroll.
- Gambar dimuat bertahap: 1 dari setiap 5 frame dulu, lalu sisanya.
- Di HP otomatis memakai set 720 px.
- Mode reduced-motion memakai still `hero-closed`.
- Ketiga chip langkah berganti menjadi **Kotak jadi · Dibuka · Pola datar**, mengikuti segmen di `manifest.json`.

## 6. Opsional nanti: "Kubus logo"

Untuk animasi loading atau penutup video: sebuah kubus 120 mm yang sisi kirinya dicetak bentuk B dan sisi kanannya P silver, persis simbol C2, berputar lalu membuka menjadi pola datar. Buat setelah hero selesai, di file terpisah `assets/3d/logo-cube.blend`, memakai B-02, B-05, B-06, dan B-07 sebagai pola.
