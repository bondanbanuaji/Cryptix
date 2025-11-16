# Aplikasi Kriptografi Paralel

## Deskripsi

Aplikasi ini merupakan implementasi dari konsep komputasi paralel yang diterapkan pada operasi kriptografi (enkripsi dan dekripsi). Aplikasi ini membandingkan kinerja antara pendekatan sequential (berurutan) dan parallel (paralel) dalam proses enkripsi dan dekripsi teks menggunakan berbagai algoritma kriptografi.

## Fitur Utama

1. **Tiga Algoritma Kriptografi:**
   - AES (Advanced Encryption Standard)
   - DES (Data Encryption Standard) - menggunakan 3DES untuk keamanan yang lebih baik
   - RSA (Rivest–Shamir–Adleman)

2. **Dua Mode Pemrosesan:**
   - Sequential: Proses enkripsi/dekripsi dilakukan secara berurutan dalam satu thread
   - Parallel: Proses enkripsi/dekripsi dibagi ke beberapa thread untuk pemrosesan paralel

3. **Pengaturan Jumlah Worker:**
   - Pengguna dapat menentukan jumlah thread worker yang akan digunakan dalam proses parallel

4. **Perbandingan Kinerja:**
   - Perbandingan waktu eksekusi antara pendekatan sequential dan parallel
   - Perhitungan speedup dan efisiensi
   - Rincian waktu transfer data dan waktu pemrosesan per worker

5. **Perbandingan Kinerja Otomatis:**
   - Tidak perlu tombol "Bandingkan Kinerja" lagi
   - Perbandingan muncul otomatis setelah kedua proses (sequential dan parallel) selesai
   - Menampilkan speedup, efisiensi, dan detail waktu eksekusi

6. **Analisis Ukuran Data & Rekomendasi:**
   - Aplikasi menganalisis ukuran data yang diproses
   - Memberikan saran pendekatan terbaik berdasarkan ukuran data:
     - Data kecil (< 1KB): Sequential lebih efisien (overhead parallel lebih besar)
     - Data sedang (1-10KB): Pertimbangan pilihan pendekatan
     - Data besar (> 10KB): Parallel lebih efisien (keuntungan > overhead)
   - Menampilkan kesimpulan berdasarkan hasil aktual

6. **Visualisasi Kinerja (Opsional):**
   - Pie chart interaktif menunjukkan perbandingan waktu eksekusi
   - Visualisasi responsif yang bekerja di berbagai ukuran layar
   - Membutuhkan matplotlib untuk fungsi visualisasi

7. **Fungsi Reset Aplikasi:**
   - Tombol "Reset Aplikasi" untuk membersihkan semua input dan output
   - Mengembalikan aplikasi ke kondisi awal
   - Membersihkan hasil dan visualisasi sebelumnya

## Arsitektur Aplikasi

### 1. Pemrosesan Sequential
- Eksekusi single-threaded
- Memproses seluruh dataset secara berurutan
- Pengukuran waktu tunggal untuk penyelesaian

### 2. Pemrosesan Parallel
- Eksekusi multi-threaded menggunakan modul threading Python
- Pembagian data: Membagi dataset menjadi potongan-potongan untuk worker berbeda
- Simulasi waktu transfer data antara thread utama dan worker
- Simulasi jarak worker yang mempengaruhi waktu transfer
- Kalkulasi jumlah worker optimal berdasarkan ukuran data
- Agregasi hasil dari banyak worker
- Perbandingan kinerja antara pendekatan sequential dan parallel
- Rincian timing yang menunjukkan waktu transfer vs waktu pemrosesan

## Cara Penggunaan

### Instalasi

1. Pastikan Anda memiliki Python 3.7+ dan pip
2. Install dependensi: `pip install -r requirements.txt`

### Penggunaan

1. Jalankan aplikasi: `python parallel_cryptography.py`
2. Masukkan teks yang ingin dienkripsi/dekripsi di kotak input
3. Pilih algoritma kriptografi (AES, DES, RSA)
4. Pilih mode (Enkripsi/Dekripsi)
5. Atur jumlah worker untuk pemrosesan parallel
6. Gunakan tombol untuk:
   - "Proses Sequential": Jalankan proses secara berurutan
   - "Proses Parallel": Jalankan proses secara paralel
   - "Bandingkan Kinerja": Bandingkan kinerja sequential vs parallel

## Konsep Implementasi

### 1. Strategi Pembagian Data
- Membagi teks besar menjadi potongan-potongan kecil (untuk demonstrasi parallel)
- Setiap potongan diproses secara independen dalam implementasi teoritis
- Dalam implementasi aktual untuk block cipher (AES, DES), karena kebutuhan akan IV dan struktur enkripsi yang konsisten, pendekatan parallel disimulasikan untuk menjaga integritas kriptografi

### 2. Distribusi Worker Paralel
- Membagi beban kerja secara virtual ke beberapa thread worker
- Setiap worker memproses bagian dari data dalam implementasi teoritis
- Dalam implementasi aktual, karena keterbatasan struktur enkripsi block cipher, pendekatan sekuensial digunakan dengan simulasi parallel untuk menunjukkan konsep

### 3. Persyaratan Keamanan dan Sinkronisasi
- Untuk block cipher (AES, DES), data tidak dapat dipisahkan secara acak karena struktur IV dan padding yang diperlukan
- Reassembly yang tepat dari potongan-potongan terenkripsi tetap dijaga untuk algoritma yang mendukung pemrosesan paralel
- Pengelolaan vector inisialisasi (IV) untuk menjaga integritas keamanan

### 4. Pertimbangan Kinerja
- Implementasi parallel digunakan untuk algoritma yang mendukung pemrosesan paralel (seperti RSA pada data besar)
- Untuk block cipher, simulasi parallel digunakan untuk menunjukkan konsep tanpa mengorbankan keamanan
- Jumlah worker berdasarkan kemampuan sistem
- Analisis overhead vs manfaat untuk berbagai ukuran data
- Kebutuhan memori untuk pemrosesan paralel

## Keuntungan dari Kriptografi Paralel

### 1. Peningkatan Kinerja
- Peningkatan kecepatan yang signifikan untuk dataset besar
- Utilisasi sumber daya yang lebih baik di seluruh banyak core CPU
- Waktu pemrosesan keseluruhan yang berkurang

### 2. Skalabilitas
- Skala linear dengan jumlah core pemrosesan yang tersedia
- Penyesuaian jumlah worker berdasarkan ukuran data
- Penanganan yang efisien dari file teks besar

### 3. Aplikasi Dunia Nyata
- Enkripsi skala besar di perusahaan
- Enkripsi real-time untuk aplikasi streaming
- Enkripsi bulk dari banyak file secara bersamaan

## Struktur Kode

- `AplikasiKriptografiParalel`: Kelas utama yang mengelola GUI dan logika aplikasi
- Fungsi enkripsi/dekripsi sequential dan parallel
- Fungsi pembagian data untuk pemrosesan paralel
- Fungsi simulasi transfer data dan jarak worker
- Antarmuka GUI dengan Tkinter

## Simulasi yang Digunakan

Aplikasi ini menyertakan elemen realistis:
- Simulasi waktu transfer data ke worker berdasarkan ukuran dan jarak
- Simulasi waktu pemrosesan untuk setiap worker
- Perbandingan kinerja yang menunjukkan efisiensi parallel

Aplikasi ini mencerminkan prinsip-prinsip komputasi paralel yang digunakan dalam dunia nyata untuk meningkatkan kinerja operasi kriptografi.