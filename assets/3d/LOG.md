# Log 3D Box Mailer

Catatan kerja tahap B-01 s.d. B-12 dari [PROMPT-3D-BLENDER-CODEX.md](../../docs/prompts/PROMPT-3D-BLENDER-CODEX.md). Skrip Blender yang disebut di bawah ada di folder scripts/.

## B-01 · 18 Desember 2026

Konversi SVG C2 dengan rsvg-convert ke PNG RGBA sRGB, straight alpha, tanpa padding tambahan. Di tex/ terdapat lid-logo-navy dan foil-mask (4096 × 773), front-mark-navy (1775 × 2048), mark-white (888 × 1024), serta inside-pattern (2048 × 2048).

Dimensi, warna, profil sRGB dan alpha diperiksa. Empat mask memiliki alpha 0 di setiap sudut. Mask tutup dan foil identik pada kanal alpha. Pola interior memakai latar navy penuh sehingga alpha sudut 255. Ubin 80 × 80 mm, simbol 14 mm pada interval 40 mm, selang-seling 20 mm, opasitas 18%. Pengulangan cocok per piksel dan tampak mulus pada review/B-01-textures.png (2 × 2).

Tahap ini di luar Blender. Tidak ada perubahan scene atau berkas .blend. Koneksi MCP perlu diverifikasi sebelum B-02 karena sebelumnya terhalang Allow Online Access.

## B-01 · Ekspor ulang 02

Belum ada versi .blend. B-01 dikerjakan ulang dari SVG master. Cadangan di versions/B-01-original/. Keempat mask identik per piksel. Titik awal pola interior digeser sehingga semua simbol di satu ubin tampil utuh. Dimensi, sRGB, alpha sudut dan pengulangan pola selang-seling lolos pemeriksaan. Pratinjau 2 × 2 di review/B-01-textures.png. Masalah spesifik yang dilihat pengguna belum dijelaskan. B-02 belum dimulai.

## B-02 · 18 Desember 2026

MCP Blender 5.2.2 LTS tersambung. Scene awal Untitled berisi tiga objek bawaan yang telah dihapus. Koleksi Box, Print, Lights, Camera, Stage dan Variants siap. Stage berisi Ground_ShadowCatcher 2000 × 2000 mm di Z=0. Shadow Catcher aktif. Viewport diperiksa di review/B-02-1.png.

Pembacaan ulang scene mengonfirmasi Metric dengan Unit Scale 0,001 (1 unit Blender = 1 mm), Cycles GPU Metal, 192 sampel, adaptive 0,01, OpenImageDenoise, seed 0 tanpa animasi, AgX Medium High Contrast, film transparan, 1600 × 1600 pada 100%, frame 1–150 pada 30 fps. File kerja box-mailer.blend dan salinan versions/B-02.blend tersimpan. Tidak ada masalah terbuka. B-03 belum dimulai.

## B-03 · 18 Desember 2026

Pola FEFCO 0427 datar di Box, 16 objek terpisah. Hasil ukur X × Y (mm) setelah modifier: Base 250 × 180, Wall_Front/Back 250 × 80, Wall_L/R 80 × 180, Wall_L_In/R_In 77 × 180, Ear_L1/L2/R1/R2 75 × 60, Lid 256 × 186, Lid_Front 256 × 80, Lid_Tuck 256 × 25 (radius luar 8), Dust_L/R 75 × 180. Bentang total 568 × 636. Pangkal flap 2 mm lurus sebelum meruncing agar bevel tidak mengurangi ukuran nominal.

Semua panel tertutup, Z 0–3 mm (Solidify even), bevel 0,3 mm dua segmen. Sebanyak 15 celah lipat 1 mm. Alur luar pada tepi panel anak, lebar 1,5 mm dan kedalaman 0,4 mm. Crease_Tools berisi pemotong Boolean tersembunyi yang mengikuti panel. Ground_ShadowCatcher hanya disembunyikan di viewport. Warna viewport untuk membedakan panel. Tampak atas review/B-03-1.png dan detail bawah review/B-03-2.png diperiksa. File box-mailer.blend dan versions/B-03.blend disimpan. Tidak ada masalah pola datar. Engsel, tabrakan saat dilipat dan ukuran dalam tertutup belum diuji (B-04).

## B-04 · Engsel dan uji tertutup · STOP

16 panel, 15 pivot di garis tengah celah. Rotasi lokal XYZ pada satu sumbu tanpa driver (fold_axis, flat_deg, closed_deg). Sudut datar 0° untuk semua panel. Sudut tertutup dalam derajat berikut dibaca kembali dari rig.

| Panel | Induk | Sumbu | Derajat |
|---|---|---|---:|
| Wall_Front | Base | X | -90 |
| Wall_Back | Base | X | 90 |
| Wall_L | Base | Y | 90 |
| Wall_R | Base | Y | -90 |
| Wall_L_In | Wall_L | Y | 180 |
| Wall_R_In | Wall_R | Y | -180 |
| Ear_L1 | Wall_L | X | -180 |
| Ear_L2 | Wall_L | X | 180 |
| Ear_R1 | Wall_R | X | -180 |
| Ear_R2 | Wall_R | X | 180 |
| Lid | Wall_Back | X | 90 |
| Lid_Front | Lid | X | 90 |
| Lid_Tuck | Lid_Front | X | 180 |
| Dust_L | Lid | Y | 90 |
| Dust_R | Lid | Y | -90 |

Pivot panel dalam Z 4,5 mm untuk ruang telinga 3 mm, lainnya Z 3 mm saat datar. Dua strip Return_Fold_L/R dalam Fold_Bridges mengikuti dinding lewat Hook tanpa driver. Sertakan saat ekspor. Lid_Tuck dilipat balik di kantong antara Lid_Front dan sisi luar Wall_Front. Dust berada di luar dinding samping. Kamera dan lampu cek dilepas.

Dua pose tanpa tumpang tindih volume pada batas sumbu geometri akhir (toleransi 0,001 mm). Jarak terdekat sambungan setelah bevel maksimum 0,956 mm tertutup dan 1 mm datar, termasuk strip (0,253 mm per sisi saat tertutup). Render MCP diperiksa di review/B-04-closed.png dan review/B-04-flat.png. Kembali datar, simpan box-mailer.blend dan versions/B-04.blend.

Perlu keputusan: panel B-03 tetap, ruang bersih antarbidang dalam sekitar 239 × 181 × 81 mm dibanding target 250 × 180 × 80 mm. Perubahan pola diperlukan untuk ukuran produksi. Belum menguji lintasan animasi. Menunggu persetujuan sebelum B-05.

## B-04-r1 · Koreksi ruang dalam · STOP

Pola baru dalam mm. Base 261 × 179, Wall_Front/Back 261 × 79, Wall_L/R 79 × 179, Wall_L_In/R_In 77 × 179, Lid 267 × 185, Lid_Front 267 × 79, Lid_Tuck 267 × 25, Dust_L/R 75 × 179. Ear tetap 75 × 60. Tebal tetap 3. Pivot, alur dan strip ikut disesuaikan. Hierarki dan semua sudut tertutup sama dengan tabel B-04. Semua sudut dikembalikan ke 0°.

Uji ulang geometri akhir di Blender. Sembilan pengukuran per sumbu dengan ray cast dua arah pada permukaan dalam. X antara Wall_L_In/R_In 250,000 mm, Y antara Wall_Front/Back 180,000 mm, Z dari Base ke Lid 80,000 mm (pembulatan 0,001 mm). Tidak ada benda memasuki volume X ±125, Y ±90, Z 3–83 mm pada toleransi 0,001 mm. Tidak ada penetrasi volume kedua pose. Celah maksimum sambungan termasuk strip 0,9556 mm tertutup dan 1 mm datar. Seluruh panel manifold. Pengujian ini untuk dua pose statis di Blender.

Render MCP diperiksa di review/B-04-r1-closed.png dan review/B-04-r1-flat.png, juga disalin ke nama standar B-04. Master box-mailer.blend dan versions/B-04-r1.blend disimpan datar. SHA-256 B-02, B-03, B-04 terverifikasi tetap. Salinan master serta gambar sebelumnya di versions/B-04-before-r1/. Menunggu persetujuan sebelum B-05.

## B-05 · Material dan cetak C2

Berdasarkan B-04-r1 (checksum tetap). Kraft_Outer #B98A5A roughness 0,85, Noise 400 dan Voronoi 680, bump 0,04, variasi ±3%. Kraft_Edge #8E6A45 pada tepi dengan gelombang 3,5 mm. Inside_Print roughness 0,7 di sisi dalam, termasuk sisi balik dinding rangkap. UV Print80 diperiksa 80 × 80 mm pada 16 panel. Tinta navy #1C2161 roughness 0,75 berbagi relief kertas via mask alpha. UV muka akhir terukur 150 mm pada Lid, tinggi 28 mm pada Wall_Front dan juga Lid_Front atas persetujuan pengguna. Arah baca dan posisi tengah cocok SVG.

Cek review/B-05-lid.png, B-05-front.png (tertutup), B-05-wall-front.png (terbuka), B-05-inside.png, B-05-inside-detail.png dan B-05-closed.png. Lampu dan kamera uji dilepas, pose datar, pengaturan render dipulihkan. Master box-mailer.blend dan versions/B-05.blend memiliki 3 tekstur tertanam dan path relatif valid. MCP CLI tidak menemukan executable blender melalui PATH. Salinan dikonfirmasi lewat /Applications/Blender.app/Contents/MacOS/Blender -b. Belum masuk B-06.

## B-06 · Kamera dan cahaya

Salinan kondisi awal yang belum disimpan di versions/pre-B-06-unsaved.blend. CAM_Hero 85 mm, yaw 45° dari -Y, elevasi 30°, jarak 1000 mm, target (0,-3,32). Empat Area di Lights, Key 5200 K, Rim 7000 K, Fill netral dan Accent #E2551F belakang bawah. Tanpa HDRI. Shadow catcher aktif. Compositor Hero_Shadow_Falloff memudarkan bayangan ke tepi dengan perlindungan area opak.

Key mengarah ke (0,-3,43) dari jarak 690 mm, azimut/elevasi utama -24°/41°, alt1 -57°/23°, alt2 -12°/69°. Render Cycles RGBA review/B-06-light.png 800² 192 sampel, B-06-alt1.png dan B-06-alt2.png 600² 32 sampel. Diperiksa visual, alpha semua sisi 0 dan bayangan semitransparan. Perbandingan review/B-06.html. Pose tertutup, opsi utama tersimpan sementara di box-mailer.blend dan versions/B-06.blend, 1600² 192 sampel. Menunggu pilihan, belum masuk B-07.

## B-07 · Animasi 150 frame · STOP

Dikerjakan Claude lewat Blender background (bukan lewat MCP) karena kuota Codex habis. Skrip: `B-07-build-animation.py`. Berdasarkan B-06 (cahaya utama, tanpa perubahan). Tiap panel diberi key di setiap frame (interpolasi linear, easing smootherstep dihitung di skrip) pada satu sumbu lipat saja.

Jadwal: 1–50 Base berputar Z 0→45° (box tertutup menghadap kamera). 50–60 Lid_Front keluar 90→72° agar kantong tuck bebas. 62–90 tutup membuka ke 110° (rel -20°). 90–98 diam. 98–108 tutup rebah ke belakang (rel -90°), Lid_Front dan Dust rata. 102–110 Lid_Tuck rata. 106–118 Wall_Back turun, tutup ikut (rel = -sudut dinding, tetap horizontal). 108–120 Wall_Front turun. 116–126 empat ear dibuka (selang 1 frame). 120–131 Wall_L_In dan Wall_R_In dibuka. 126–138 Wall_L turun, 129–141 Wall_R turun. 141–150 diam (pola datar).

Kamera CAM_Hero: azimut tetap -45°, elevasi 30° (f1) → 38° (f100) → 62° (f150). Target dan jarak dihitung per frame dari bounding semua panel, dibuat halus (envelope ±14 frame + Gaussian σ6). Margin terkecil 8,34% dari lebar bingkai (frame 102), frame lain lebih longgar. Data di review/B-07-margins.json.

Uji tabrakan (BVH, 150 frame, semua pasangan panel): tidak ada tabrakan baru di luar kontak pose tertutup bawaan B-04 (ear/dinding, tuck/Lid_Front, tuck/Wall_Front, dust/dinding samping), yang hilang tepat setelah panel itu bergerak. Satu pengecualian: Lid/Wall_Back frame 100–113 (≤25 segitiga) berupa tembus engsel di sudut lipat 90°, ketebalan karton 3 mm, tidak terlihat di render.

Render cek 800² 48 sampel: frame 1, 25, 50, 62, 75, 90, 100, 106, 112, 125, 136, 150 → review/B-07-fXXX.png, contact sheet di atas latar #0E1033 di review/B-07-sheet.png. Waktu ±4 dtk/frame pada 800²/48 sampel. Master box-mailer.blend dan versions/B-07.blend disimpan. Menunggu persetujuan sebelum B-08.

## B-08 · Uji sebelum render panjang

Dikerjakan Claude lewat Blender background. Pengaturan final terbaca dari scene: Cycles, 192 sampel, adaptive 0,01, denoise OpenImageDenoise, seed 0 dan tidak dianimasikan, GPU Metal.

Kedip: frame 48–51 dirender 800² dengan pengaturan final. Selisih rata-rata antar-frame berurutan 0,63 / 0,56 / 0,53 (halus, tanpa lonjakan). Frame 49 dirender dua kali: selisih rata-rata 0,0027, artinya hasil tetap pada seed yang sama dan tidak berkedip.
Waktu: 1600² pada 192 sampel, frame 75 = 21,8 dtk, frame 125 = 22,8 dtk, frame 150 = 22,5 dtk. Perkiraan 150 frame ±56 menit.
Alpha: keempat sudut 0, tepi bingkai 0, bayangan semi-transparan. Margin konten (termasuk ekor bayangan, alpha > 8): terkecil 6,8% di frame 75 (hanya bayangan; panel box sendiri minimal 8,3% menurut B-07).
Tekstur: tiga PNG tertanam (packed), tidak ada file hilang. Jalur relatif `//../tex/...` menunjuk ke folder yang tidak ada dari lokasi master, tapi tidak berpengaruh karena sudah tertanam.
Gambar: review/B-08-full75.png dan B-08-full150.png (1600², alpha).
Belum ada perubahan scene. Menunggu persetujuan sebelum B-09.

## B-09 · Still resolusi tinggi dan varian navy foil · STOP

Dikerjakan Claude lewat Blender background. Master box-mailer.blend tidak diubah.

Still kraft 2400², 192 sampel, GPU Metal, di render/stills/: hero-closed.png (frame 25, 48 dtk), hero-open.png (frame 90, 42 dtk), hero-dieline.png (frame 150, 36 dtk). Skrip: B-09-render-stills.py.

Varian navy foil: file terpisah box-mailer-navy.blend (skrip B-09-build-navy-foil.py), material baru Navy_Foil_Board salinan Kraft_Outer. Papan navy #1C2161 (±variasi), roughness 0,6, relief serat dikurangi. Foil perak #C9CDD3 pada logo tutup (mask alpha yang sama dengan foil-mask.png), metallic 1, roughness 0,22, deboss 0,15 mm. Simbol dinding depan blind deboss 0,3 mm dengan tone navy lebih gelap. Tepi flute tetap kraft. Karena logam hitam tanpa lingkungan, varian ini diberi world gelap dan kartu pemantul putih (Foil_Reflector) yang hanya terlihat oleh sinar glossy, tidak oleh kamera maupun cahaya difus, sehingga hanya foil yang terang. Kartu dan world ini hanya ada di box-mailer-navy.blend. Still: render/stills/hero-navy-foil.png (frame 25, 2400²).
Catatan: dengan material baru, tutup navy sedikit berkilau karena memantulkan kartu pemantul. Specular papan diturunkan ke 0,25 supaya tidak keruh.

Contact sheet review/B-09-stills.png. Belum menjalankan render urutan. Menunggu persetujuan sebelum B-10.

## B-11 · Ekspor GLB

Dikerjakan Claude lewat Blender background, bersamaan dengan render B-10 (CPU saja). Skrip: B-11-export-glb.py. Master box-mailer.blend tidak diubah (ekspor dari salinan di memori).

export/box.glb (pose tertutup, frame 1, rotasi Base 0°) = 513.048 byte. export/box-flat.glb (pola datar, frame 150, rotasi Base 0°) = 514.988 byte. Keduanya jauh di bawah 3 MB. Y-up, satuan meter (empty induk skala 0,001 karena scene dalam mm), modifier diterapkan, tanpa kamera, lampu, shadow catcher, maupun alat crease tersembunyi. 21 objek mesh, sekitar 2.550 segitiga, 5 material, 3 tekstur tertanam (inside-pattern 2048², lid-logo 4096×773, front-mark 1775×2048).

Material disederhanakan agar kompatibel glTF (node prosedural tidak bisa diekspor): GLB_Kraft #B98A5A, GLB_KraftEdge #8E6A45, GLB_Inside memakai inside-pattern.png dengan UV Print80. Logo cetak diekspor sebagai decal (bidang tipis 0,06 mm di atas permukaan, alpha dari PNG), posisi dihitung dari UV Lid150 dan Front28 pada mesh hasil modifier: tutup 150 × 28,3 mm, simbol 24,3 × 28 mm di Wall_Front dan Lid_Front. Tidak ada bake atlas.
Tidak dibuat: normal map flute/serat 1024 dari spesifikasi; sebagai gantinya tepi karton berwarna polos. Bisa ditambahkan nanti bila viewer 3D benar-benar dipakai.

Cek: GLB diimpor ulang di scene kosong (EEVEE, lampu sederhana) dan dirender, review/B-11-glb.png. Ukuran bounding closed 274 × 192 × 86 mm, flat 577 × 631 × 3 mm. Bentuk, logo, dan pola dalam sama dengan render Cycles; warna di pratinjau agak pucat karena lampu uji, bukan karena file.

## B-10 · Render urutan (150 frame)

Dikerjakan Claude lewat Blender background (skrip B-10-render-seq.py), Cycles Metal GPU. 1600×1600, PNG RGBA 8-bit, 192 sampel, denoise OpenImageDenoise, seed tetap, latar transparan. Output render/seq/box_0001..0150.png, log render/render.log. Sekitar 22 detik per frame (total sekitar 56 menit). Hasil: 150 frame lengkap, semuanya 1600×1600 RGBA, sudut alpha 0, tidak ada frame kosong.

## B-12 · Urutan frame untuk web

Dikerjakan Claude dengan scripts/optimize-3d.py (Pillow WebP, method 6, alpha quality 65), jalan otomatis setelah render B-10.

seq/box_001..150.webp: 1200 px, kualitas 88, total 4,84 MB (target < 7 MB). seq-m/box_001..150.webp: 720 px, kualitas 82, total 2,16 MB (target < 2,5 MB). stills/: hero-closed, hero-open, hero-dieline, dan hero-navy-foil dalam ukuran 1600 dan 2400. seq/manifest.json berisi jumlah frame, ukuran, pola nama, total byte, dan segmen (tertutup 1–50, terbuka 50–100, pola datar 100–150); file inilah yang dibaca hero mockup.

Cek: review/B-12-web.png (frame 1, 25, 50, 75, 100, 125, 150 di atas #0E1033). Tidak ada halo di tepi pada latar navy. GLB belum dikompres ulang dengan gltf-transform karena sudah 0,5 MB.

## B-13 · Urutan frame varian navy foil

Dikerjakan Claude lewat Blender background (skrip scripts/B-13-render-seq-navy.py) dari box-mailer-navy.blend, dengan animasi B-07 yang sama (17 objek beranimasi). Setelan sama dengan B-10: Cycles Metal GPU, 1600×1600, PNG RGBA 8-bit, 192 sampel, latar transparan. Output render/seq-navy/box_0001..0150.png, log render/render-navy.log. Sekitar 22–29 detik per frame. File .blend tidak disimpan ulang. Uji 5 frame di 800 px sebelum render penuh: papan navy, foil perak di logo tutup, deboss depan, tepi kraft.

Hasil: 150 frame lengkap, semuanya 1600×1600 RGBA, sudut alpha 0, tidak ada frame kosong.

Konversi web otomatis dengan `scripts/optimize-3d.py --variant navy`: seq-navy/ 1200 px kualitas 88, total 4,81 MB; seq-navy-m/ 720 px kualitas 82, total 2,12 MB. seq-navy/manifest.json ditulis, dan `"variants": ["navy"]` ditambahkan ke seq/manifest.json supaya mockup menampilkan tombol Kraft / Navy foil.

Cek: review/B-13-navy-web.png (frame 1, 25, 50, 75, 100, 125, 150 di atas #0E1033). Box navy tetap terbaca di latar hero gelap karena warnanya lebih terang dari latar dan tepinya kraft. Tombol warna dites di mockup pada 1440 px dan 375 px: frame navy dimuat dari seq-navy (desktop) dan seq-navy-m (HP), label aksesibilitas, spek "Cetak luar", dan teks contoh produk ikut berganti.

Catatan: seq/manifest.json juga punya `"mobileVariants": ["navy"]`. Tanpa kunci itu, HP memakai frame navy versi desktop. Artifact mockup memakai cara ini karena batas 512 file per versi, jadi seq-navy-m/ tidak ikut diunggah ke sana.
