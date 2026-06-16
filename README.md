# Penyelesaian Soal Bab 11
**Buku**: Numerical Methods for Engineers
**Soal**: 11.1 – 11.28
**Bahasa**: Python

---

## 📚 Pustaka yang Digunakan
- **NumPy**: Operasi matriks dan aljabar linier
- **SciPy**: Metode numerik teruji
- **SymPy**: Perhitungan bentuk simbolik
- **Matplotlib**: Visualisasi grafik

---

## 📝 Ringkasan Penyelesaian

### 11.1 Sistem Tridiagonal
**Metode**: Eliminasi Gauss
**Hasil**: x1 = 97.6190, x2 = 94.2857, x3 = 89.0476

### 11.2 Invers Matriks via Dekomposisi LU
**Metode**: Dekomposisi LU + Penyelesaian vektor satuan
**Hasil**: Matriks invers yang akurat

### 11.3 Algoritma Thomas
**Metode**: Khusus sistem persamaan tridiagonal
**Hasil**: T1 = 2.0475, T2 = 2.0875, T3 = 2.0875, T4 = 2.0875

### 11.4 Validasi Dekomposisi Cholesky
**Metode**: Cek kesamaan A = L × Lᵀ
**Hasil**: Terbukti dekomposisi valid

### 11.5 Dekomposisi Cholesky & Penyelesaian Sistem
**Metode**: Dekomposisi Cholesky + substitusi maju-mundur
**Hasil**: a0 = 2.3427, a1 = 0.9283, a2 = 0.3270

### 11.6 Dekomposisi Cholesky Manual
**Metode**: Perhitungan elemen demi elemen
**Hasil**: Matriks segitiga bawah L yang memenuhi A = L × Lᵀ

### 11.7 Cholesky untuk Matriks Diagonal
**Metode**: Akar kuadrat elemen diagonal
**Hasil**: L = [[3,0,0],[0,5,0],[0,0,2]]

### 11.8 Gauss-Seidel dengan Relaksasi
**Metode**: Iterasi Gauss-Seidel, λ=1.2, toleransi 5%
**Hasil**: Konvergen dalam 8 iterasi

### 11.9 Konsentrasi Reaktor
**Metode**: Iterasi Gauss-Seidel
**Hasil**: c1 = 220.51, c2 = 142.32, c3 = 185.71

### 11.10 Iterasi Jacobi
**Metode**: Iterasi Jacobi, toleransi 5%
**Hasil**: Konvergen dalam 15 iterasi

### 11.11 Gauss-Seidel Sistem Linier
**Metode**: Iterasi sampai kesalahan relatif <5%
**Hasil**: x1 = 2.00, x2 = -3.00, x3 = 5.00

### 11.12 Gauss-Seidel Tanpa & Dengan Relaksasi
**Metode**: λ=1.0 dan λ=0.95
**Hasil**: Lebih cepat konvergen dengan λ=0.95

### 11.13 Gauss-Seidel 3 Persamaan
**Metode**: Susun ulang agar matriks dominan diagonal
**Hasil**: x1 = 4.00, x2 = 6.00, x3 = -8.00

### 11.14 Analisis Konvergensi
**Kesimpulan**: Tidak konvergen jika garis sejajar/tidak ada solusi unik

### 11.15 Uji Konvergensi
**Hasil**: Set 1 konvergen, Set 2 lambat, Set 3 tidak konvergen

### 11.16 Solusi & Bilangan Kondisi
**Metode**: Eliminasi Gauss + perhitungan bilangan kondisi
**Hasil**: Semua variabel bernilai 1

### 11.17 Sistem Persamaan Nonlinier
**Metode**: Iterasi titik tetap
**Hasil**: Solusi (1, 2) dan (4, -12)

### 11.18 Sistem Produksi
**Metode**: Eliminasi Gauss
**Hasil**: Transistor = 120, Resistor = 100, Chip = 150

### 11.19 Matriks Hilbert
**Metode**: Analisis kestabilan numerik
**Hasil**: Sangat tidak stabil, kesalahan perhitungan besar

### 11.20 Matriks Vandermonde
**Metode**: Solusi + analisis kondisi
**Hasil**: Lebih stabil dibanding matriks Hilbert

### 11.21 Matriks Augmentasi
**Metode**: Gabung matriks A dengan matriks identitas
**Hasil**: Siap digunakan untuk mencari invers

### 11.22 Bentuk Matriks Persamaan
**Metode**: Susun ke bentuk standar Ax = b
**Hasil**: Didapat solusi, transpose, dan invers matriks

### 11.23 Perbandingan Jumlah Operasi
**Metode**: Hitung langkah perhitungan
**Hasil**: Algoritma Thomas jauh lebih efisien

### 11.24 Program Algoritma Thomas
**Metode**: Implementasi umum untuk sistem tridiagonal
**Hasil**: Sama dengan contoh buku

### 11.25 Program Dekomposisi Cholesky
**Metode**: Fungsi umum untuk matriks simetris definit positif
**Hasil**: Valid dan akurat

### 11.26 Program Gauss-Seidel
**Metode**: Versi umum dengan batas toleransi
**Hasil**: Dapat diterapkan ke berbagai sistem

### 11.27 Persamaan Diferensial ke Aljabar
**Metode**: Diskritisasi ruang
**Hasil**: Sistem linier + grafik profil konsentrasi

### 11.28 Sistem Pita Lebar 5
**Metode**: Eliminasi khusus matriks pita
**Hasil**: x = [1, 1, 1, 1, 1]