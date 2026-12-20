# Evorise Knowledge

Pustaka framework, teori dan modul metodologi untuk pekerjaan Evorise Consulting, ditayangkan sebagai dasbor per kategori dengan ringkasan belajar tiap framework.

## Isi

| Berkas | Fungsi |
|---|---|
| `index.html` | Dasbor (ikhtisar, belajar per kategori, pustaka, daftar yang masih perlu dari Azka) |
| `data/frameworks.json` | Basis data lengkap, satu entri per baris |
| `data/frameworks.csv` | Data yang sama untuk dibuka di Excel atau Google Sheets |
| `src/` | Sumber data dan skrip perakit |

Cakupan saat ini: 269 entri dalam 25 keluarga dan 6 kelompok. 149 entri punya ringkasan belajar (inti dan poin kunci).

## Memperbarui

1. Ubah atau tambah entri di `src/rows_b1.py`, `src/rows_b2.py`, `src/rows_b3.py`. Ringkasan untuk 109 entri pertama ada di `src/sum_b1.py`.
2. Jalankan `python3 src/build.py`. Skrip menolak ID ganda, URL ganda, nomor urut yang bolong, dan nama proyek di teks.
3. Commit dan push. GitHub Pages menayangkan ulang sendiri.

## Menayangkan di GitHub Pages

Settings → Pages → Source: Deploy from a branch → Branch `main`, folder `/ (root)`.

## Catatan mutu

- Ringkasan ditulis dari pengetahuan umum tentang tiap framework, belum dari pembacaan penuh sumbernya. Cek sumber asli sebelum mengutip.
- Tautan diambil dari hasil pencarian dan belum dibuka satu per satu.
- Label "Mungkin berbayar/login" masih dugaan.
- Tahun dikosongkan bila belum pasti.
- Isinya framework umum saja, tanpa konteks proyek.
