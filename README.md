# PaDi UMKM — Seller Dashboard Prototype

Prototype HTML satu file dari desain Figma **Seller/Dashboard v2.0** (node `35:7678`, file key `JtaBKNKnXspnAMgIvWwlox`), memakai Design System PaDi.

## Isi

- `index.html` — prototype lengkap (~1.25 MB). Semua aset (logo PaDi, ikon Vuesax, badge level, banner, avatar) sudah **ter-inline base64**, jadi bisa dibuka langsung dari disk tanpa folder pendukung.
- `src/` — sumber build: partial HTML (`p1`–`p13b`, `c1`–`c6`, `j1`–`j3`), `build.py` (gabung partial + inline aset), script export ikon dari Figma API, dan folder `icons/`.

## Cara build ulang

```bash
cd src
python3 gen_fx_css.py        # regenerate CSS ikon fx_* (p13b.html)
python3 build.py             # gabung partial -> ../index.html
```

## Catatan implementasi

- **Ikon & logo** diekspor langsung dari Figma API sebagai SVG (bukan digambar ulang). Ikon monokrom dirender via CSS `mask-image` agar warnanya bisa diatur `currentColor`.
- **Sidebar** punya area scroll sendiri (`position: sticky`, `height: calc(100vh - 73px)`, `overscroll-behavior: contain`) sehingga konten tengah tidak ikut bergeser saat sidebar di-scroll.
- **Panel Info Penting** dibatasi tinggi 410px (≈ 2.5 kartu) dengan scroll sendiri supaya section "Promo Makin Untung Hari Ini" tidak terpotong.
- **Panel kanan** tidak sticky; disembunyikan pada viewport ≤ 1400px.
- **Perlu Tindakan Segera** memakai titik merah berdenyut (animasi 2.2s, otomatis nonaktif saat `prefers-reduced-motion: reduce`).

## Halaman

| File | Isi |
|---|---|
| `index.html` | Dashboard **Performa Toko** — tab Performa Toko/Financing, banner, Perlu Tindakan Segera, Tender Kilat (biru), Grafik Penjualan, Produk Terlaris, Sumber Pengunjung, Repeat Order, Info Tender Kilat, Pusat Informasi Financing |
| `financing.html` | Halaman **Financing** — tab aktif Financing, Informasi Tagihan (3 kartu, kartu pertama teal gradient), Transaksi yang dapat diajukan (PO Financing & Invoice Financing), Evaluasi Pengajuan (2 tabel), Rekomendasi Penyedia Pinjaman (4 logo) |

Navigasi antar halaman lewat tab: tab **Financing** di `index.html` → `financing.html`, tab **Performa Toko** di `financing.html` → `index.html`.

## Sumber desain
- Dashboard: node `35:7678`
- Financing: node `52:9450`

Preview: `preview-dashboard.png`, `preview-financing.png`.
