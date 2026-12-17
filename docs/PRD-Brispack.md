# PRD Brispack — Website & Sistem Aplikasi

18 Desember 2026 · Versi dokumen hidup: https://claude.ai/artifact/MbktQ8eWJ1ggAXZQ6wSYaT

## Ringkasan produk

Brispack membangun dua produk yang saling terhubung: website company profile + katalog untuk menghasilkan prospek (brispack.com), dan Monitoring Management System internal untuk mengelola order sampai pengiriman (app.brispack.com).

**Perusahaan.** PT Bris Pack Indonesia adalah produsen custom packaging, corrugated box, folding carton, dan percetakan offset di Jl. Raya Jamanis Rajapolah, Kab. Tasikmalaya, Jawa Barat. Pengalaman 5+ tahun, didukung 12 jenis mesin cetak dan finishing (flexo, offset SM52, die cut, laminating, spot UV, hot stamp, dll).

**Masalah yang diselesaikan.**

- Calon pembeli (brand lokal, UMKM F&B, korporat) butuh cara cepat melihat model box dan minta penawaran.
- Tim marketing menerima permintaan lewat WhatsApp tanpa pencatatan terpusat, sehingga prospek mudah hilang.
- Produksi custom (ukuran, bahan, finishing berbeda tiap order) sulit dipantau tanpa sistem: status order, jadwal mesin, stok bahan, dan pengiriman tersebar.

**Kondisi saat ini.** Website adalah satu halaman (single page) bilingual ID/EN dengan formulir penawaran yang mengirim ke WhatsApp. Terdapat bug JavaScript di halaman (`renderClients` gagal karena elemen daftar klien tidak ada). Sistem app.brispack.com sudah berjalan (Django, "Inventory Online") dengan menu per role. Modul Designs File sudah menyimpan 589 desain, dan sudah ada data 84 pelanggan, Work Order, serta Sales Contract.

## Tujuan & metrik keberhasilan

Tujuan utama: menaikkan jumlah penawaran yang masuk dan mempercepat order dari penawaran sampai pengiriman. Target angka di bawah adalah usulan awal; baseline perlu diukur dulu setelah analytics terpasang.

| Tujuan | Metrik | Target usulan (6 bulan setelah rilis) |
| --- | --- | --- |
| Lebih banyak prospek dari website | Jumlah permintaan penawaran (form + klik WhatsApp) per bulan | +50% dari baseline |
| Prospek tidak hilang | % permintaan yang tercatat di sistem (lead) | 100% |
| Respons cepat | Median waktu balasan pertama ke prospek | < 2 jam kerja |
| Konversi | % lead menjadi sales order | baseline + 10 poin |
| Ketepatan produksi | % order selesai sesuai tanggal janji | ≥ 90% |
| Visibilitas | Order aktif dengan status terkini di sistem | 100% |
| Website ditemukan | Peringkat Google untuk "custom box Tasikmalaya", "corrugated box Jawa Barat" | Halaman 1 |
| Performa | Lighthouse Performance & SEO (mobile) | ≥ 90 |

**Di luar lingkup rilis pertama:** pembayaran online, e-commerce checkout dengan harga tetap, aplikasi mobile native.

## Persona & pengguna

Ada dua kelompok pengguna: pembeli eksternal di website, dan staf internal di sistem.

| Persona | Produk | Kebutuhan utama | Hambatan saat ini |
| --- | --- | --- | --- |
| Pemilik UMKM F&B (martabak, snack, pastry) | Website | Lihat contoh box, harga kisaran, minimum order, minta penawaran cepat | Tidak ada info MOQ/harga, harus tanya via WA |
| Brand owner (skincare, parfum, fashion) | Website | Box premium (rigid, finishing spot UV/hot stamp), contoh portofolio | Belum ada galeri portofolio/klien |
| Procurement korporat / pabrik | Website | Box master corrugated volume besar, spesifikasi teknis (flute, gramatur), profil perusahaan resmi | Tidak ada halaman spesifikasi & dokumen legal |
| Admin / Super Admin | Sistem | Kelola user, hak akses, data master | — |
| Marketing / Sales | Sistem | Catat lead, buat penawaran, ubah jadi sales order, pantau pelanggan | Lead tersebar di WhatsApp |
| PPIC / Kepala Produksi | Sistem | Jadwalkan job per mesin, pantau progres & hasil produksi | Jadwal manual |
| Operator mesin | Sistem | Lihat job hari ini, input hasil & reject | Laporan di kertas |
| Gudang | Sistem | Stok bahan baku (kertas, karton, tinta) & barang jadi | Stok tidak real-time |
| Pengiriman / Logistik | Sistem | Surat jalan, jadwal kirim, bukti terima | — |
| Keuangan | Sistem | Invoice, pembayaran, piutang | — |
| Owner / Direksi | Sistem | Dashboard omzet, order, produksi, kinerja mesin | Tidak ada ringkasan terpusat |

Persona sistem di atas masih asumsi dari jenis usaha; perlu dicocokkan dengan modul yang ada setelah login.

## Website publik brispack.com

Website baru dipecah dari satu halaman menjadi multi-halaman agar setiap produk bisa ditemukan di Google, dan setiap permintaan penawaran tercatat di sistem sebelum diteruskan ke WhatsApp.

### Isi website saat ini (acuan konten)

| Bagian | Isi yang ada |
| --- | --- |
| Navigasi | Tentang, Visi Misi, Produk & Layanan, Mesin, Hubungi Kami, toggle bahasa ID/EN |
| Hero | "Elevate Your Brand with Custom Box", tombol Minta Penawaran & Lihat Katalog |
| Tentang | Profil singkat, 5+ tahun pengalaman, 100% kualitas terjamin |
| Visi & Misi | 1 visi, 4 misi |
| Katalog | 26 item dalam 5 kategori, filter per kategori, zoom gambar, tombol "Minta penawaran" per item |
| Mesin | 12 mesin: Flexo, Digital A3+, Eccentric Slotter, Stitching, Rotary Cutting Slitter, Tying, Hot Stamp/Emboss, Laminating, Paper Folding, Pond Die Cut, Offset SM52, Spot UV |
| Kontak | 2 nomor WA, marketing@brispack.com, Tasikmalaya; form (nama, perusahaan, jenis produk, pesan) → kirim via WhatsApp |
| Lainnya | Tombol WhatsApp melayang |

Kategori katalog: Corrugated Box (5), Custom Box (7), Folding Carton (5), Layanan Cetak (7), Food & Beverage (4).

### Sitemap baru

| Halaman | URL | Isi & fitur |
| --- | --- | --- |
| Beranda | `/` | Hero, keunggulan, kategori unggulan, mesin, logo klien, testimoni, CTA penawaran |
| Tentang Kami | `/tentang` | Profil, sejarah, visi-misi, legalitas, foto pabrik, tim |
| Katalog | `/produk` | Grid produk, filter kategori & industri, pencarian |
| Kategori | `/produk/{kategori}` | Deskripsi kategori (SEO), daftar produk |
| Detail produk | `/produk/{kategori}/{slug}` | Galeri foto, deskripsi, spesifikasi (bahan, flute, gramatur, ukuran, finishing), MOQ, estimasi waktu produksi, produk terkait, tombol penawaran |
| Layanan Cetak & Finishing | `/layanan` | Offset, digital, finishing premium dengan contoh hasil |
| Mesin & Fasilitas | `/fasilitas` | 12 mesin dengan foto, fungsi, kapasitas |
| Portofolio | `/portofolio` | Studi kasus per klien/industri, foto sebelum-sesudah |
| Industri | `/industri/{slug}` | Landing page per segmen: F&B, kosmetik, fashion, elektronik, korporat |
| Artikel | `/blog`, `/blog/{slug}` | Edukasi kemasan untuk SEO |
| FAQ | `/faq` | MOQ, lead time, proses desain, pengiriman, pembayaran |
| Minta Penawaran | `/penawaran` | Form RFQ lengkap (lihat di bawah) |
| Kontak | `/kontak` | Alamat, Google Maps, jam operasional, WA, email |
| Kebijakan Privasi | `/privasi` | Wajib karena mengumpulkan data pribadi (UU PDP) |

Semua halaman tersedia dalam ID (default) dan EN dengan URL terpisah (`/en/...`).

### Fitur website

1. **Form Minta Penawaran (RFQ)** — field: nama, perusahaan, no. WA, email, kategori & produk (bisa dari tombol produk), ukuran P×L×T, bahan, jumlah, finishing, jumlah warna cetak, unggah desain/referensi (PDF/AI/JPG, maks. 20 MB), tanggal dibutuhkan, catatan.
    1. Data disimpan sebagai **lead** di app.brispack.com melalui API, lalu pengguna diarahkan ke WhatsApp dengan pesan terisi otomatis berisi nomor lead.
    2. Email notifikasi ke marketing@brispack.com dan konfirmasi ke pembeli.
    3. Proteksi spam: honeypot + rate limit (tanpa CAPTCHA yang mengganggu).
2. **Keranjang penawaran** — pengunjung bisa menambah beberapa produk lalu mengirim satu RFQ.
3. **Katalog dikelola dari CMS** — admin menambah/mengubah produk, foto, kategori tanpa developer.
4. **Kalkulator estimasi (fase 2)** — kisaran harga berdasarkan ukuran, bahan, jumlah.
5. **SEO** — meta title/description per halaman, schema.org (Organization, LocalBusiness, Product, FAQ), sitemap.xml, robots.txt, hreflang ID/EN, Open Graph, URL ramah.
6. **Analytics** — GA4 + event: klik WA, kirim RFQ, lihat produk, unduh katalog; Google Search Console; Meta Pixel opsional.
7. **Unduh katalog PDF** — opsional dengan meminta nama + WA (lead).
8. **Tombol WhatsApp melayang** — rotasi antar 2 nomor marketing.
9. **Lightbox galeri** — zoom gambar produk seperti sekarang.
10. **Bilingual** — semua konten dari CMS punya versi ID & EN.

### Perbaikan dari website lama

- Bug JS `renderClients` (elemen daftar klien tidak ada) — tambahkan section klien atau hapus skripnya.
- Form tidak menyimpan data; hanya membuka WhatsApp.
- Tidak ada alamat lengkap dan peta (alamat lengkap hanya muncul di halaman login app).
- Ikon emoji di blok kontak diganti ikon SVG.

## Sistem app.brispack.com

Sistem sudah berjalan sebagai aplikasi Django bernama "Inventory Online". Untuk role Marketing, menu yang tersedia hanya **Designs File**, yang menyimpan 589 desain. Modul lain sudah ada tetapi disembunyikan per role: `/master/customer/` mengalihkan akun Marketing kembali ke Designs, dan form desain merujuk ke Work Order serta Sales Contract (`WO-20261019-001 - SC-20261019-001`). PRD ini mempertahankan sistem tersebut dan melengkapinya.

### Kondisi saat ini (ditelusuri dengan akun Marketing)

| Halaman | URL | Isi & fitur |
| --- | --- | --- |
| Login | `/accounts/` | Username, password, tampilkan password, tombol Masuk; alamat & kontak perusahaan di footer |
| Layout | semua halaman | Sidebar menu per role, pencarian menu (Ctrl+K), nama & role user, Logout |
| Daftar desain | `/master/designs/` | Kartu ringkasan (Total 589, Disetujui 0, Review 42, Revisi 0); cari nama/kode/tag; filter format (12 jenis: CDR, PSD, AI, PDF, PNG, JPG, SVG, EPS, INDD, FIG, ZIP/RAR, lainnya) & status; tabel 12 baris/halaman (50 halaman); Export Excel; lihat, ubah, hapus |
| Detail desain | `/master/designs/{id}/view/` | Kode `DSN-YYYYMMDD-NNNN`, pelanggan, work order, status, pembuat, tanggal, tags, deskripsi; daftar file (nama, format, versi, keterangan) dengan Preview & Download |
| Tambah/ubah desain | `/master/designs/create/` | Nama desain (wajib), pelanggan (opsional, 84 data `CUST-xxxxx`), work order (opsional), status (Draft, Review, Disetujui, Perlu Revisi, Diarsipkan), tags, deskripsi, banyak file per desain (nama, format, versi, file, keterangan) |
| Django Admin | `/admin/` | Halaman login admin bawaan Django dapat diakses publik |

### Temuan & perbaikan

- Nama aplikasi tidak konsisten: "Monitoring Management System" di login, "Inventory Management System / Inventory Online" di dalam; "INDOENSIA" salah ketik.
- Status tidak dipakai konsisten: kartu "Disetujui" bernilai 0, padahal ada desain berjudul "APPROVE" yang berstatus Diarsipkan. Kartu ringkasan juga tidak menampilkan Draft dan Diarsipkan.
- 12 desain terbaru tidak terhubung ke pelanggan maupun WO, sehingga riwayat desain per pelanggan tidak bisa ditelusuri. Pelanggan sebaiknya wajib diisi.
- Ada kode pelanggan salah ketik: `CUCST-00077`. Kode harus dibuat otomatis oleh sistem, bukan diketik.
- Dropdown pelanggan (84 opsi) tanpa pencarian; ganti combobox yang bisa dicari + tombol tambah pelanggan cepat.
- Format file diisi manual; seharusnya terdeteksi otomatis dari ekstensi. Versi file seharusnya naik otomatis saat revisi diunggah.
- Tombol aksi berupa emoji tanpa label; ganti ikon SVG dengan label, dan hapus memakai dialog konfirmasi (soft delete).
- `/admin/` Django terbuka ke internet; batasi dengan allowlist IP/VPN, pindahkan path, dan wajibkan 2FA.

### Modul target

| # | Modul | Fungsi utama | Pengguna | Status sekarang |
| --- | --- | --- | --- | --- |
| 1 | Autentikasi & akun | Login, logout, lupa & ganti password, kunci akun, log aktivitas | Semua | Ada (login/logout) |
| 2 | User & hak akses | User, role, permission per modul/aksi | Admin | Ada (menu per role); perlu dicek dengan akun Admin |
| 3 | Dashboard | KPI order aktif, terlambat, omzet, utilisasi mesin, stok kritis, lead baru | Owner, semua | Belum terlihat |
| 4 | Data master | Pelanggan, produk/model box, bahan, finishing, mesin, supplier | Admin, Marketing | Pelanggan ada (tersembunyi untuk Marketing) |
| 5 | Designs File | Library desain multi-file, versi, status, preview, export | Desainer, Marketing | **Ada**, diperbaiki sesuai temuan di atas |
| 6 | Approval proof | Kirim link proof ke pelanggan, setujui/minta revisi, riwayat komentar | Marketing, pelanggan | Baru (status saja yang ada) |
| 7 | Lead / CRM | Lead dari website & manual, pipeline, follow-up | Marketing | Baru |
| 8 | Penawaran | Hitung harga, versi, PDF, persetujuan | Marketing, Owner | Baru |
| 9 | Sales Contract / SO | Konversi penawaran, DP, tanggal janji kirim | Marketing | Ada (kode `SC-`) |
| 10 | Work Order / SPK | Routing proses, jadwal mesin, QR | PPIC | Ada (kode `WO-`) |
| 11 | Monitoring produksi | Status per tahap, hasil & reject, downtime | Operator, Kepala Produksi | Perlu dicek dengan akun Produksi |
| 12 | Quality control | Checklist QC, lolos/reject, foto | QC | Perlu dicek |
| 13 | Inventori | Stok bahan & barang jadi, penerimaan, pemakaian per WO, opname | Gudang | Kemungkinan ada (nama aplikasi "Inventory"); perlu dicek |
| 14 | Pembelian | Permintaan & PO ke supplier | Gudang, Keuangan | Perlu dicek |
| 15 | Pengiriman | Surat jalan, jadwal, bukti terima | Logistik | Perlu dicek |
| 16 | Keuangan | Invoice, pembayaran, piutang | Keuangan | Perlu dicek |
| 17 | Laporan | Penjualan, produksi, stok, piutang; Excel/PDF | Owner, Keuangan | Export Excel ada di Designs |
| 18 | CMS website | Produk, kategori, portofolio, artikel untuk brispack.com | Admin, Marketing | Baru |
| 19 | Notifikasi | Lead baru, proof disetujui, order terlambat, stok kritis | Semua | Baru |

Modul berstatus "perlu dicek" harus diaudit dengan akun Admin atau role terkait sebelum desain detail dimulai.

## User flow utama

Alur order end-to-end (diagram ada di versi dokumen hidup):

```mermaid
flowchart LR
    A[RFQ dari website] --> B[Lead tercatat] --> C[Penawaran] --> D{Disetujui?}
    D -- tidak: revisi penawaran --> C
    D -- ya --> E[Sales order + DP] --> F[Proof desain] --> G[SPK dan produksi] --> H{QC lolos?}
    H -- tidak: rework --> G
    H -- ya --> I[Barang jadi] --> J[Surat jalan, kirim] --> K[Invoice dan bayar] --> L[Order selesai]
```

Penawaran yang ditolak kembali direvisi, dan hasil yang gagal QC kembali ke produksi; setiap langkah mengubah status order sehingga terlihat di dashboard.

**Flow pendukung:**

1. **Login** — buka `/accounts/` → isi username & password → Masuk → dashboard sesuai role; gagal 5 kali → akun dikunci 15 menit.
2. **Operator** — scan QR di SPK → pilih tahap → Mulai → Selesai + input qty hasil & reject.
3. **Admin CMS** — tambah produk → isi ID & EN, foto, spesifikasi → Publish → tampil di katalog website.

## Kebutuhan fungsional

Prioritas: **P0** wajib di rilis pertama, **P1** rilis kedua, **P2** nanti.

### Website

| ID | Kebutuhan | Prioritas |
| --- | --- | --- |
| W-01 | Pengunjung melihat katalog, memfilter per kategori/industri, dan mencari produk | P0 |
| W-02 | Halaman detail produk menampilkan galeri, spesifikasi, MOQ, estimasi lead time | P0 |
| W-03 | Pengunjung mengirim RFQ; data tersimpan sebagai lead dengan nomor unik (mis. `LD-2026-0001`) | P0 |
| W-04 | Setelah submit, pengunjung diarahkan ke WhatsApp dengan pesan berisi nomor lead & ringkasan | P0 |
| W-05 | Notifikasi email ke marketing dan email konfirmasi ke pengunjung | P0 |
| W-06 | Upload file desain di RFQ (PDF, AI, CDR, JPG, PNG; maks. 20 MB) | P0 |
| W-07 | Konten bilingual ID/EN dengan URL terpisah & hreflang | P0 |
| W-08 | Semua konten dikelola dari CMS | P0 |
| W-09 | Keranjang penawaran multi-produk | P1 |
| W-10 | Portofolio, testimoni, logo klien | P1 |
| W-11 | Blog & FAQ | P1 |
| W-12 | Unduh katalog PDF dengan gate lead | P1 |
| W-13 | Kalkulator estimasi harga | P2 |
| W-14 | Portal pelanggan: lacak status order & setujui proof desain | P2 |

### Sistem

| ID | Kebutuhan | Prioritas |
| --- | --- | --- |
| S-01 | Login dengan username & password; kunci akun sementara setelah 5 kali gagal | P0 |
| S-02 | Lupa password via email; admin dapat reset password user | P0 |
| S-03 | Role & permission per modul (lihat, buat, ubah, hapus, setujui) | P0 |
| S-04 | Lead dari website otomatis masuk dengan status "Baru" dan ditugaskan ke marketing (round-robin) | P0 |
| S-05 | Membuat penawaran dari lead: item, spesifikasi, qty, harga satuan, diskon, PPN 11%, masa berlaku; ekspor PDF berlogo | P0 |
| S-06 | Penawaran memiliki versi; penawaran disetujui dikonversi menjadi sales order dalam 1 klik | P0 |
| S-07 | Sales order mencatat DP, tanggal janji kirim, dan file desain final | P0 |
| S-08 | SPK dibuat dari SO dengan routing proses dan mesin; dicetak dengan QR code | P0 |
| S-09 | Operator memperbarui status tahap & input qty hasil/reject dari HP (scan QR SPK) | P0 |
| S-10 | Dashboard menampilkan order per status, order terlambat, lead baru | P0 |
| S-11 | Stok bahan berkurang otomatis sesuai pemakaian SPK; peringatan stok minimum | P1 |
| S-12 | Surat jalan dari SO; pengiriman parsial; upload bukti terima | P1 |
| S-13 | Invoice dari surat jalan/SO; catat pembayaran; laporan piutang | P1 |
| S-14 | Jadwal produksi per mesin (tampilan kalender/Gantt) | P1 |
| S-15 | Laporan & ekspor Excel/PDF | P1 |
| S-16 | Notifikasi WhatsApp otomatis ke pelanggan (order diproses, dikirim) | P2 |
| S-17 | Audit log semua perubahan data | P0 |
| S-18 | Designs: pelanggan wajib diisi; format & versi file otomatis; unggah revisi menaikkan versi; pencarian pelanggan di dropdown | P0 |
| S-19 | Designs: link proof untuk pelanggan (preview PDF/PNG), tombol Setujui / Minta Revisi, status berubah otomatis | P1 |
| S-20 | Akses /admin/ Django dibatasi IP/VPN dan wajib 2FA | P0 |

## Kebutuhan non-fungsional

| Aspek | Kebutuhan |
| --- | --- |
| Performa website | LCP < 2,5 dtk di 4G, gambar WebP/AVIF responsif + lazy load, CDN |
| Performa sistem | Halaman daftar < 1 dtk untuk 10.000 baris (paginasi server-side) |
| Mobile | Website mobile-first; modul operator & gudang nyaman dipakai di HP Android 6 inci |
| Keamanan | HTTPS wajib, password di-hash (bcrypt/argon2), CSRF, rate limit login, sesi timeout 8 jam, 2FA opsional untuk Admin/Owner |
| Privasi | Kepatuhan UU PDP No. 27/2022: kebijakan privasi, persetujuan di form, data lead hanya untuk tim marketing |
| Ketersediaan | Uptime 99,5%; backup database harian, simpan 30 hari, uji restore bulanan |
| Aksesibilitas | Kontras WCAG AA, label form, navigasi keyboard |
| Browser | Chrome, Safari, Edge, Firefox 2 versi terakhir; Chrome Android |
| Bahasa | Website ID/EN; sistem Bahasa Indonesia |
| Zona waktu & format | WIB, Rupiah (Rp 1.250.000), tanggal DD/MM/YYYY |
| Audit | Semua aksi create/update/delete/approve tercatat (user, waktu, sebelum-sesudah) |
| Skalabilitas | Siap untuk ± 50 user internal bersamaan dan 5.000 pengunjung website/hari |

## Model data & integrasi

Website dan sistem memakai satu backend dan satu database, sehingga produk di katalog dan lead dari website langsung terbaca di sistem.

### Entitas utama

| Entitas | Atribut kunci | Relasi |
| --- | --- | --- |
| User | username, nama, email, no. HP, role, status aktif | punya banyak Role |
| Role / Permission | nama role, modul, aksi | — |
| Customer | nama, perusahaan, NPWP, alamat, kontak, segmen industri | punya banyak Lead, Quotation, SalesOrder |
| Product (katalog) | slug, nama ID/EN, kategori, deskripsi, spesifikasi, MOQ, foto, status publish | milik Category |
| Category | slug, nama ID/EN, urutan | punya banyak Product |
| Material | jenis (kertas/karton/flute), gramatur, ukuran, satuan, harga beli, stok, stok minimum | dipakai WorkOrder |
| Machine | nama, jenis proses, kapasitas/jam, status | dipakai WorkOrderStep |
| Lead | nomor, sumber (web/WA/manual), produk, spesifikasi, qty, file, status, PIC | milik Customer |
| Quotation | nomor, versi, item, subtotal, diskon, PPN, berlaku s.d., status | dari Lead |
| SalesOrder | nomor, tanggal janji kirim, DP, status | dari Quotation |
| WorkOrder (SPK) | nomor, qty target, routing, QR | dari SalesOrder |
| WorkOrderStep | tahap, mesin, operator, mulai/selesai, qty hasil, reject | milik WorkOrder |
| StockMovement | material/barang jadi, masuk/keluar, qty, referensi | ke WorkOrder/PO/DO |
| DeliveryOrder | nomor, tanggal, kendaraan, item, bukti terima | dari SalesOrder |
| Invoice / Payment | nomor, jatuh tempo, total, terbayar | dari SalesOrder/DO |
| AuditLog | user, aksi, entitas, data sebelum-sesudah, waktu | — |
| Design (sudah ada) | kode DSN-YYYYMMDD-NNNN, nama, status, tags, deskripsi, pembuat | milik Customer, terkait WorkOrder; punya banyak DesignFile |
| DesignFile (sudah ada) | nama, format, versi, file, keterangan | milik Design |

### Integrasi

| Integrasi | Kegunaan | Prioritas |
| --- | --- | --- |
| WhatsApp (link `wa.me`) | Redirect RFQ ke marketing | P0 |
| Email SMTP (domain brispack.com) | Notifikasi lead, lupa password, kirim penawaran/invoice | P0 |
| Object storage (S3-compatible) | File desain, foto produk, bukti kirim | P0 |
| Google Analytics 4 & Search Console | Pengukuran trafik dan konversi | P0 |
| Google Maps embed | Lokasi pabrik di halaman kontak | P0 |
| WhatsApp Business API | Notifikasi otomatis ke pelanggan | P2 |
| Software akuntansi (mis. Accurate/Jurnal) | Sinkron invoice & pembayaran | P2 |

### Usulan teknologi

Sistem saat ini terkonfirmasi memakai Django (form multi-file memakai formset Django, dan `/admin/` adalah Django Admin). Backend dilanjutkan dengan Django + Django REST Framework + PostgreSQL. Website publik memakai Next.js (SSR/SSG untuk SEO) yang membaca API yang sama, atau template Django jika tim ingin satu codebase.

## Roadmap, risiko & pertanyaan terbuka

Rilis pertama fokus pada alur lead sampai produksi (diagram ada di versi dokumen hidup):

| Fase | Isi |
| --- | --- |
| Fase 1 · MVP (P0) — prospek tercatat, order terpantau | Website multi-halaman + CMS; RFQ tersimpan jadi lead; login, user, role, audit log; lead, penawaran, SO; SPK + monitoring produksi; dashboard dasar |
| Gerbang | UAT dan go-live |
| Fase 2 · Operasional (P1) — stok, kirim, tagih | Inventori dan pembelian; pengiriman, surat jalan; invoice dan piutang; jadwal mesin (Gantt); laporan dan ekspor; portofolio, blog, FAQ |
| Gerbang | UAT fase 2 |
| Fase 3 · Lanjutan (P2) — layanan mandiri pelanggan | Kalkulator estimasi harga; portal pelanggan, proof; notifikasi WA Business API; integrasi akuntansi |

Setiap fase baru dimulai setelah UAT fase sebelumnya lolos; durasi tiap fase ditetapkan setelah estimasi tim pengembang.

### Risiko

| Risiko | Dampak | Mitigasi |
| --- | --- | --- |
| Fitur sistem yang sudah berjalan berbeda dari modul usulan | Rework, scope membengkak | Audit sistem lama sebelum desain; petakan fitur yang dipertahankan |
| Migrasi data lama (pelanggan, order) tidak bersih | Laporan salah | Template impor Excel + validasi + uji coba migrasi |
| Operator enggan input data di HP | Monitoring produksi kosong | UI scan QR 2 klik, pelatihan, pilot di 1 mesin dulu |
| Rumus harga penawaran kompleks (bahan, warna, finishing) | Penawaran salah harga | Workshop dengan marketing & owner; rumus bisa diatur admin |
| Spam di form RFQ | Lead palsu | Honeypot, rate limit, verifikasi nomor WA |
| Foto produk berkualitas rendah | Website kurang meyakinkan | Sesi foto produk & pabrik sebelum go-live |

### Pertanyaan terbuka

- [ ] Modul apa saja yang terlihat oleh akun Admin/Owner di app.brispack.com? Akun Marketing hanya melihat Designs File, jadi audit lengkap perlu akun Admin
- [ ] Apakah sistem baru dibangun ulang atau melanjutkan kode yang ada (teknologi saat ini)?
- [ ] Rumus perhitungan harga penawaran dan siapa yang menyetujui diskon?
- [ ] Berapa MOQ dan lead time standar per kategori produk?
- [ ] Apakah harga boleh ditampilkan (kisaran) di website?
- [ ] Struktur organisasi & jumlah user per role?
- [ ] Daftar klien yang boleh ditampilkan logonya?
- [ ] Apakah ada software akuntansi yang sudah dipakai?
- [ ] Hosting & domain saat ini dikelola di mana?
