# BRISPACK · Iso Solid

Identitas C2 menyatukan huruf B dan P pada dua sisi kotak. Gunakan berkas master di folder ini. Bentuk huruf berasal dari [Archivo](fonts/Archivo.ttf) dengan bobot 700 dan lebar 110, berlisensi [SIL OFL](fonts/Archivo-OFL.txt). Semua huruf di SVG telah diubah menjadi kurva.

## Ruang dan ukuran

Sisakan ruang kosong di setiap sisi minimal setinggi bagian atas P yang membentuk kantong tertutup, diukur pada rusuk luar kanan (44 dari 120 unit tinggi simbol). Lebar minimum simbol 16 px dan logo horizontal 96 px. Untuk tab 16 px gunakan favicon khusus. Ikon aplikasi memakai ruang 20% di atas dan bawah.

## Palet

| Warna | HEX | Penggunaan |
|---|---|---|
| Navy | #1C2161 | B, nama, logo satu warna |
| Midnight | #0E1033 | Latar gelap |
| Silver | #A9AFB8 | Sisi P |
| Kraft | #B98A5A | Simulasi bahan |
| Paper | #EEECE8 | Latar terang |
| Oranye | #E2551F | Hanya tombol, dilarang pada logo |

## Pemilihan berkas

| Kebutuhan | Berkas |
|---|---|
| Header terang atau gelap | logo-horizontal.svg atau logo-mono-white.svg |
| Ruang vertikal | logo-stacked.svg |
| Simbol mandiri | logo-mark.svg atau logo-mark-white.svg |
| Tab peramban | favicon.svg adaptif, favicon-32.png sebagai cadangan |
| Invoice dan PDF | logo-mono-navy.svg |
| Emboss atau foil | logo-mark-white.svg sebagai pola satu warna. Pisahkan pelat finishing dan uji cetak pada bahan asli. |
| Profil WhatsApp | icon-512.png |
| Aplikasi dan iOS | icon-192.png, icon-512.png dan apple-touch-icon-180.png |
| Render 3D dan aplikasi tanpa dukungan SVG | logo-mark-2048.png, logo-horizontal-2048.png atau logo-mono-white-2048.png |

## Pemakaian

Pertahankan rasio, ruang kosong dan kontras. Pilih versi putih pada navy dan versi navy pada kraft. Beri lapisan navy pada foto ramai sebelum menempatkan logo putih.

Jangan meregangkan, mengganti warna, menambah bayangan atau gradasi, menggeser panel, maupun menempatkan logo langsung di atas foto ramai. Perbandingan latar dalam preview.html juga menampilkan kombinasi kontras rendah untuk pengujian.

## Inventaris ekspor

| Berkas | Ukuran (byte) | Dimensi PNG |
|---|---:|---|
| favicon.svg | 348 | — |
| logo-horizontal.svg | 3817 | — |
| logo-mark-white.svg | 324 | — |
| logo-mark.svg | 324 | — |
| logo-mono-navy.svg | 3817 | — |
| logo-mono-white.svg | 3817 | — |
| logo-stacked.svg | 4129 | — |
| apple-touch-icon-180.png | 3308 | 180 × 180 |
| favicon-32.png | 863 | 32 × 32 |
| icon-192.png | 3511 | 192 × 192 |
| icon-512.png | 11919 | 512 × 512 |
| logo-horizontal-2048.png | 45982 | 2048 × 386 |
| logo-mark-2048.png | 159314 | 2048 × 2363 |
| logo-mono-white-2048.png | 34228 | 2048 × 386 |

## Huruf situs

Logo tetap memakai Archivo yang sudah diubah menjadi kurva. Situs memakai Red Hat (Google Fonts, SIL OFL).

- Red Hat Display, tebal 600–700, untuk judul, label kapital, harga dan angka.
- Red Hat Text, tebal 400–600, untuk teks, tombol dan formulir.

Skala ukuran ada di variabel `--fs-*` dalam `mockup/index.html`. Jangan menulis ukuran px baru di luar skala ini.

| Token | Ukuran | Dipakai untuk |
|---|---|---|
| `--fs-xs` | 12 px | Label kapital, kode, meta. Ini ukuran paling kecil. |
| `--fs-sm` | 14 px | Teks sekunder, tabel, catatan |
| `--fs-base` | 16 px | Teks utama, tombol, formulir |
| `--fs-md` | 18 px | Paragraf pembuka, judul kartu |
| `--fs-lg` | 20–24 px | Judul kecil (h3) |
| `--fs-xl` | 30 px | Harga besar |
| `--fs-h2` | 30–48 px | Judul bagian, angka statistik |
| `--fs-h1` | 36–60 px | Judul semua halaman |
| `--fs-hero` | 38–76 px | Hanya judul hero beranda |
