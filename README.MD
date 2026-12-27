# Knapsack Wisata – Tugas Besar AKA

Optimasi pemilihan destinasi wisata dengan algoritma **0/1 Knapsack**, disertai perbandingan running time versi **iteratif (Dynamic Programming)** dan **rekursif**.

Proyek ini dibuat untuk Tugas Besar mata kuliah Analisis Kompleksitas Algoritma, S1 Informatika, Semester Ganjil 2026/2027.

📓 **Notebook analisis:** [`Tubes_AKA_Knapsack.ipynb`](Tubes_AKA_Knapsack.ipynb)

---

## Studi Kasus

Wisatawan biasanya punya anggaran terbatas, sementara pilihan destinasinya banyak. Proyek ini mencari kombinasi destinasi yang memberikan **total rating tertinggi** tanpa melebihi anggaran.

| Komponen Knapsack | Pada kasus ini |
|---|---|
| Item | Destinasi wisata |
| Berat (weight) | Harga tiket masuk (ribu rupiah) |
| Nilai (value) | Rating destinasi |
| Kapasitas (W) | Anggaran wisatawan |

## Dataset

[Indonesia Tourism Destination](https://www.kaggle.com/datasets/aprabowo/indonesia-tourism-destination) (Kaggle), file `tourism_with_id.csv`.

Dari 437 destinasi, 137 destinasi gratis dikeluarkan karena tidak memakai anggaran, sehingga tersisa 300 destinasi berbayar. Harga tiket dikonversi ke satuan ribu rupiah (dibulatkan ke atas) agar tabel DP tidak terlalu besar.

## Algoritma

| Versi | Pendekatan | Kompleksitas Waktu |
|---|---|---|
| Rekursif | Setiap destinasi bercabang: diambil atau tidak | O(2ⁿ) |
| Iteratif | Tabel DP berukuran (n+1) × (W+1) | O(n·W) |

## Hasil Pengujian

Pengujian memakai anggaran tetap Rp100.000 (W = 100). Setiap ukuran n diuji 5 kali dengan sampel acak, lalu running time-nya dirata-rata.

| n | Rekursif (ms) | Iteratif (ms) |
|---|---|---|
| 5 | 0,012 | 0,128 |
| 10 | 0,190 | 0,245 |
| 15 | 3,058 | 0,383 |
| 20 | 56,800 | 0,465 |
| 24 | 210,259 | 0,580 |

- Versi rekursif hanya unggul pada n sangat kecil (di bawah sekitar 10).
- Setelah itu, running time rekursif naik secara eksponensial. Pada n = 24, versi rekursif sekitar 360 kali lebih lambat.
- Kedua versi selalu menghasilkan total rating yang sama. Perbedaannya hanya pada efisiensi waktu.

## Fitur Web

1. **Rekomendasi Destinasi**: pilih kota, kategori, dan anggaran, lalu web menampilkan kombinasi destinasi terbaik.
2. **Perbandingan Running Time**: atur jumlah destinasi (n) dan anggaran, lalu lihat grafik perbandingan kedua versi secara langsung.

## Cara Menjalankan

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Anggota Kelompok

| NIM | Nama |
1. 109082500100 - Akhmad Noval Annur
2. 109082500219 - Satriya Wahyu Prakoso
3. 109082500137 - Zhafif Yusuf Al-Amin


Kelas S1IF-13-04 · Dosen: MIH