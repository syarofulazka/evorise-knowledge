# Evorise Knowledge

Pustaka framework, teori dan modul metodologi untuk pekerjaan Evorise Consulting, ditayangkan sebagai dasbor per kategori dengan ringkasan belajar tiap framework.

## Isi

| Berkas | Fungsi |
|---|---|
| `index.html` | Dasbor (ikhtisar, belajar per kategori, pustaka, daftar yang masih perlu dari Azka) |
| `data/frameworks.json` | Basis data lengkap, satu entri per baris |
| `data/frameworks.csv` | Data yang sama untuk dibuka di Excel atau Google Sheets |
| `src/` | Sumber data dan skrip perakit |

Cakupan saat ini: 347 entri dalam 25 keluarga dan 6 kelompok.

## Memperbarui

1. Ubah atau tambah entri di `src/rows_b1.py`, `src/rows_b2.py`, `src/rows_b3.py`, `src/rows_b4.py`, `src/rows_b5.py`, `src/rows_b6.py`, `src/rows_b7.py`, `src/rows_b8.py`, `src/rows_b9.py` (catatan baca putaran 10), `src/rows_b10.py`. Ringkasan untuk 109 entri pertama ada di `src/sum_b1.py`.
2. Jalankan `python3 src/build.py`. Skrip menolak ID ganda, URL ganda, nomor urut yang bolong, dan nama proyek di teks.
3. Commit dan push. GitHub Pages menayangkan ulang sendiri.

## Menayangkan di GitHub Pages

Settings → Pages → Source: Deploy from a branch → Branch `main`, folder `/ (root)`.

## Catatan mutu

- Ringkasan ditulis dari pengetahuan umum tentang tiap framework, kecuali entri berstatus "Sudah dibaca penuh" atau "Dibaca sebagian" (teks dibaca langsung) dan "Fakta kunci diekstrak" (ringkasan mesin atas dokumen; angka perlu dicek ke sumber). Cek sumber asli sebelum mengutip.
- Tautan diambil dari hasil pencarian dan belum dibuka satu per satu.
- Label "Mungkin berbayar/login" masih dugaan.
- Tahun dikosongkan bila belum pasti.
- Isinya framework umum saja, tanpa konteks proyek.
