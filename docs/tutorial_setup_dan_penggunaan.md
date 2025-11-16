# Tutorial Setup dan Penggunaan Aplikasi Kriptografi Paralel

## Daftar Isi

1. [Pendahuluan](#pendahuluan)
2. [Persyaratan Sistem](#persyaratan-sistem)
3. [Instalasi Aplikasi](#instalasi-aplikasi)
4. [Struktur Folder](#struktur-folder)
5. [Konfigurasi Awal](#konfigurasi-awal)
6. [Panduan Penggunaan](#panduan-penggunaan)
7. [Fitur dan Fungsionalitas](#fitur-dan-fungsionalitas)
8. [Troubleshooting](#troubleshooting)
9. [Tips dan Trik](#tips-dan-trik)

## Pendahuluan

Aplikasi Kriptografi Paralel adalah aplikasi yang dirancang untuk membandingkan kinerja antara pendekatan enkripsi/dekripsi secara sequential (berurutan) dan parallel (paralel). Aplikasi ini memungkinkan pengguna untuk menguji berbagai algoritma kriptografi (AES, DES, RSA) dan mengevaluasi efisiensi dari pendekatan komputasi paralel untuk operasi keamanan data.

## Persyaratan Sistem

Sebelum memulai, pastikan sistem Anda memenuhi persyaratan berikut:

### Minimum System Requirements:
- **Sistem Operasi**: Windows 7+, macOS 10.12+, atau Linux (dengan Python 3.7+)
- **RAM**: Minimum 1 GB
- **Python**: Versi 3.7 atau lebih baru
- **Penyimpanan**: 50 MB ruang kosong

### Dependencies yang Dibutuhkan:
- **cryptography** (versi >= 41.0.7)
- **tkinter** (biasanya sudah termasuk dalam instalasi Python standar)

## Instalasi Aplikasi

### Langkah 1: Clone atau Download Proyek

Jika Anda mengunduh proyek dari repositori:

```bash
git clone <url_repositori>
cd <folder_proyek>
```

### Langkah 2: Persiapan Lingkungan Virtual (Opsional tapi Disarankan)

Membuat lingkungan virtual membantu menghindari konflik dependensi:

```bash
# Membuat virtual environment
python3 -m venv kriptografi_env

# Aktifkan virtual environment
# Di Linux/Mac:
source kriptografi_env/bin/activate
# Di Windows:
kriptografi_env\Scripts\activate
```

### Langkah 3: Instal Dependencies

Setelah masuk ke folder proyek, instal dependensi yang diperlukan:

```bash
cd "/media/boba/DATA/STT Wastukancana/SEMESTER 5/KOMPUTASI PARALEL/TUGAS/tugas besar/kriptografi"
pip install -r requirements.txt
```

> **Catatan**: Jika Anda ingin menggunakan fitur visualisasi, pastikan matplotlib terinstal:
> ```bash
> pip install matplotlib
> ```

### Langkah 4: Verifikasi Instalasi

Pastikan semua dependensi terinstal dengan benar:

```bash
python3 -c 'import tkinter, cryptography; print("Instalasi berhasil")'
```

Jika tidak ada error, instalasi telah berhasil.

## Struktur Folder

Setelah instalasi selesai, struktur folder aplikasi akan tampak seperti berikut:

```
kriptografi/
├── docs/                           # Folder dokumentasi
│   └── tutorial_setup_dan_penggunaan.md
├── parallel_cryptography.py         # File utama aplikasi
├── parallel_cryptography_analysis.md # Analisis konsep
├── requirements.txt                 # Daftar dependensi
├── test_functionality.py            # File pengujian
└── README.md                        # Dokumentasi utama
```

## Konfigurasi Awal

### Generate Kunci (Opsional)

Aplikasi secara otomatis akan menghasilkan kunci jika Anda tidak menyediakan kunci sendiri. Namun, jika Anda ingin menggunakan kunci kustom:

1. Klik tombol **"Generate Kunci"** pada antarmuka aplikasi
2. Kunci akan dihasilkan dan ditampilkan di kolom kunci
3. Anda juga dapat memasukkan kunci yang telah Anda siapkan sebelumnya

### Pengaturan Aplikasi

Pada antarmuka utama, terdapat beberapa pengaturan yang dapat Anda atur:

- **Algoritma**: Pilih antara AES, DES, atau RSA
- **Jumlah Worker**: Tentukan jumlah thread paralel (1-10)
- **Mode**: Pilih antara Enkripsi atau Dekripsi
- **Kunci**: Masukkan kunci enkripsi/dekripsi

## Panduan Penggunaan

### Langkah 1: Menjalankan Aplikasi

Untuk menjalankan aplikasi, gunakan perintah berikut dari folder proyek:

```bash
cd "/media/boba/DATA/STT Wastukancana/SEMESTER 5/KOMPUTASI PARALEL/TUGAS/tugas besar/kriptografi"
python3 parallel_cryptography.py
```

Aplikasi akan membuka jendela GUI dengan beberapa komponen utama:

1. **Teks Input**: Tempat memasukkan teks yang ingin diproses
2. **Teks Output**: Tempat menampilkan hasil proses enkripsi/dekripsi
3. **Pengaturan Kriptografi**: Algoritma, jumlah worker, mode, dan kunci
4. **Tombol Aksi**: Proses Sequential, Proses Parallel, Bandingkan Kinerja
5. **Hasil dan Kinerja**: Area untuk menampilkan informasi kinerja

### Langkah 2: Contoh Penggunaan Enkripsi AES

Berikut contoh penggunaan aplikasi untuk mengenkripsi teks:

1. **Masukkan teks input**:
   - Buka aplikasi dan masukkan teks di kotak input, misalnya: "Ini adalah contoh teks rahasia"

2. **Pilih algoritma**:
   - Pada dropdown "Algoritma", pilih "AES"

3. **Atur mode**:
   - Pastikan mode diatur ke "Enkripsi" (radio button)

4. **Generate kunci**:
   - Klik tombol "Generate Kunci" untuk membuat kunci acak

5. **Atur jumlah worker**:
   - Pada spinbox "Jumlah Worker", atur ke jumlah yang diinginkan (misalnya 4)

6. **Jalankan proses sequential**:
   - Klik tombol "Proses Sequential"
   - Perhatikan hasil di kotak output dan informasi waktu di area hasil

7. **Jalankan proses parallel**:
   - Klik tombol "Proses Parallel"
   - Perhatikan hasil dan perbandingan waktu eksekusi

8. **Perbandingan otomatis**:
   - Setelah menjalankan kedua proses (sequential dan parallel), perbandingan kinerja akan muncul otomatis
   - Pie chart visualisasi akan menampilkan perbandingan secara grafis

### Langkah 3: Contoh Penggunaan Dekripsi AES

Setelah Anda memiliki teks terenkripsi:

1. **Masukkan teks terenkripsi**:
   - Salin hasil enkripsi ke kotak input

2. **Gunakan kunci yang sama**:
   - Gunakan kunci yang digunakan untuk enkripsi sebelumnya

3. **Ubah mode ke dekripsi**:
   - Pilih radio button "Dekripsi"

4. **Jalankan proses**:
   - Klik "Proses Sequential" atau "Proses Parallel"
   - Hasil dekripsi akan muncul di kotak output

## Fitur dan Fungsionalitas

### 1. Algoritma Kriptografi

#### AES (Advanced Encryption Standard)
- **Deskripsi**: Algoritma enkripsi simetris yang paling umum digunakan
- **Keamanan**: Sangat aman dengan kunci 128, 192, atau 256-bit
- **Kecepatan**: Cepat dan efisien untuk data besar

#### DES (Data Encryption Standard) - Implementasi 3DES
- **Deskripsi**: Algoritma enkripsi simetris yang lebih lama, menggunakan 3DES untuk meningkatkan keamanan
- **Keamanan**: Lebih lemah dari AES, tetapi masih digunakan dalam beberapa sistem lama
- **Kecepatan**: Sedang

#### RSA (Rivest–Shamir–Adleman)
- **Deskripsi**: Algoritma enkripsi asimetris
- **Keamanan**: Sangat aman tetapi lebih lambat dari AES
- **Kecepatan**: Lambat, lebih cocok untuk data kecil

### 2. Mode Pemrosesan

#### Sequential Processing
- **Deskripsi**: Proses satu thread, eksekusi berurutan
- **Gunakan ketika**: Data kecil atau sistem dengan satu core
- **Keuntungan**: Tidak ada overhead dari manajemen thread

#### Parallel Processing
- **Deskripsi**: Proses multi-thread, data dibagi untuk pemrosesan bersamaan
- **Gunakan ketika**: Data besar dan sistem dengan multi-core
- **Keuntungan**: Waktu eksekusi yang lebih cepat untuk data besar

### 3. Analisis Kinerja

Aplikasi menyediakan informasi kinerja detail:

- **Waktu Eksekusi**: Waktu total untuk proses
- **Speedup**: Perbandingan kecepatan antara pendekatan sequential dan parallel
- **Efisiensi**: Persentase efisiensi dari pendekatan parallel
- **Detail Waktu Worker**: Breakdown waktu transfer dan pemrosesan per worker

### 4. Pengaturan Lanjutan

#### Jumlah Worker
- **Rentang**: 1 hingga 10 worker
- **Saran**: Gunakan jumlah worker kurang dari atau sama dengan jumlah core CPU

#### Simulasi Jarak Worker
- **Deskripsi**: Menyimulasikan waktu transfer data ke worker tergantung jarak
- **Gunakan ketika**: Menguji efek dari latensi jaringan dalam sistem terdistribusi

## Troubleshooting

### Masalah Umum dan Solusi

#### 1. Error saat menjalankan aplikasi: "ModuleNotFoundError: No module named 'cryptography'"
**Solusi**:
```bash
pip install cryptography
```

#### 2. Error saat menjalankan aplikasi: "No module named '_tkinter'"
**Solusi** (Ubuntu/Debian):
```bash
sudo apt-get install python3-tk
```

**Solusi** (CentOS/RHEL):
```bash
sudo yum install tkinter
```

**Solusi** (macOS):
```bash
brew install python-tk
```

#### 3. Aplikasi berjalan tetapi GUI tidak muncul
**Kemungkinan penyebab**: Issue dengan display atau X11 forwarding
**Solusi**: 
- Pastikan Anda memiliki layar grafis yang tersedia
- Jika menggunakan SSH, pastikan X11 forwarding diaktifkan: `ssh -X user@host`

#### 4. Enkripsi gagal atau hasil dekripsi tidak sesuai
**Kemungkinan penyebab**: Kunci yang tidak cocok
**Solusi**: Pastikan menggunakan kunci yang sama untuk enkripsi dan dekripsi

#### 5. Kinerja tidak meningkat dengan pendekatan parallel
**Kemungkinan penyebab**: 
- Dataset terlalu kecil
- Jumlah worker terlalu banyak untuk ukuran data
- Overhead thread lebih besar dari keuntungan parallel

**Solusi**: 
- Gunakan dataset yang lebih besar
- Sesuaikan jumlah worker (biasanya 2-8 untuk kebanyakan sistem)

## Tips dan Trik

### 1. Pemilihan Algoritma
- **Untuk data besar**: Gunakan AES
- **Untuk kompatibilitas sistem lama**: Gunakan DES (3DES)
- **Untuk enkripsi asimetris**: Gunakan RSA (tetapi untuk data kecil saja)

### 2. Optimasi Jumlah Worker
- **Data kecil (< 1KB)**: Gunakan 1-2 worker
- **Data sedang (1-10KB)**: Gunakan 2-4 worker  
- **Data besar (> 10KB)**: Gunakan 4-8 worker
- **Sangat besar (> 1MB)**: Gunakan 8-10 worker

### 3. Pengujian Kinerja
- Gunakan berbagai ukuran data untuk melihat pola kinerja
- Bandingkan hasil sequential vs parallel untuk pengambilan keputusan
- Catat efisiensi untuk berbagai jumlah worker

### 4. Fitur Visualisasi dan Reset
- **Visualisasi Pie Chart**: Diagram lingkaran menunjukkan perbandingan waktu eksekusi (membutuhkan matplotlib)
- **Tombol Reset**: Gunakan tombol "Reset Aplikasi" untuk membersihkan semua input, output, dan hasil sebelumnya
- **Tampilan Responsif**: Antarmuka menyesuaikan ukuran jendela aplikasi

### 5. Keamanan
- Simpan kunci dengan aman dan tidak dalam bentuk plain text
- Gunakan kunci dengan panjang yang cukup untuk tingkat keamanan yang diinginkan
- Perbarui aplikasi jika ada patch keamanan untuk library cryptography

### 6. Menganalisis Hasil
- **Speedup > 1**: Pendekatan parallel lebih cepat
- **Speedup < 1**: Pendekatan sequential lebih cepat
- **Efisiensi tinggi**: Pendekatan parallel optimal
- **Efisiensi rendah**: Mungkin ada overhead yang terlalu besar

## Kesimpulan

Aplikasi Kriptografi Paralel ini memberikan alat yang komprehensif untuk memahami dan menganalisis perbedaan antara pendekatan sequential dan parallel dalam operasi kriptografi. Dengan antarmuka yang ramah pengguna dan dukungan untuk berbagai algoritma kriptografi, aplikasi ini sangat cocok untuk pembelajaran dan eksperimen komputasi paralel dalam konteks keamanan data.

Gunakan aplikasi ini untuk:
- Mengeksplorasi efek dari parallel processing terhadap kinerja kriptografi
- Memahami trade-off antara keamanan dan kinerja
- Melakukan eksperimen ilmiah tentang efisiensi komputasi paralel
- Belajar konsep-konsep dasar dalam sistem terdistribusi dan pemrograman paralel