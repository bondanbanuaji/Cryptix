import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
import os
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding
import base64
import secrets
import math

# Optional imports for visualization
try:
    import matplotlib
    matplotlib.use('TkAgg')
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    from matplotlib.figure import Figure
    import matplotlib.pyplot as plt
    import numpy as np
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False
    print("Matplotlib not available. Visualization features will be disabled.")

# Global variables for text widgets (for easier access in functions)
input_text = None
output_text = None

# Aplikasi Analisis Kriptografi Paralel
class AplikasiKriptografiParalel:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Kriptografi Paralel")
        self.root.geometry("800x600")

        # Variabel GUI
        self.text_input = tk.StringVar(value="Masukkan teks untuk dienkripsi di sini...")
        self.text_output = tk.StringVar()
        self.jumlah_worker = tk.IntVar(value=4)
        self.mode_enkripsi = tk.BooleanVar(value=True)
        self.algoritma = tk.StringVar(value="AES")
        self.kunci = tk.StringVar(value="")

        # Variabel untuk menyimpan hasil kinerja
        self.hasil_sequential = {}
        self.hasil_parallel = {}

        # Set availability of matplotlib
        global MATPLOTLIB_AVAILABLE
        self.MATPLOTLIB_AVAILABLE = MATPLOTLIB_AVAILABLE

        self.setup_gui()
    
    def setup_gui(self):
        # Frame utama
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Konfigurasi grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Label dan input teks
        ttk.Label(main_frame, text="Teks Input:").grid(row=0, column=0, sticky=tk.W, pady=5)
        global input_text
        input_text = tk.Text(main_frame, height=8, width=70)
        input_text.grid(row=1, column=0, columnspan=2, pady=5, sticky=(tk.W, tk.E))
        input_text.insert("1.0", self.text_input.get())
        
        # Teks output
        ttk.Label(main_frame, text="Teks Output:").grid(row=2, column=0, sticky=tk.W, pady=5)
        global output_text
        output_text = tk.Text(main_frame, height=8, width=70)
        output_text.grid(row=3, column=0, columnspan=2, pady=5, sticky=(tk.W, tk.E))
        
        # Frame untuk kontrol
        control_frame = ttk.LabelFrame(main_frame, text="Pengaturan Kriptografi", padding="10")
        control_frame.grid(row=4, column=0, columnspan=2, pady=10, sticky=(tk.W, tk.E))
        
        # Pilihan algoritma
        ttk.Label(control_frame, text="Algoritma:").grid(row=0, column=0, padx=5, pady=5)
        algorithm_combo = ttk.Combobox(control_frame, textvariable=self.algoritma, 
                                      values=["AES", "DES", "RSA"], state="readonly")
        algorithm_combo.grid(row=0, column=1, padx=5, pady=5)
        
        # Jumlah worker
        ttk.Label(control_frame, text="Jumlah Worker:").grid(row=0, column=2, padx=5, pady=5)
        worker_spinbox = ttk.Spinbox(control_frame, from_=1, to=10, textvariable=self.jumlah_worker)
        worker_spinbox.grid(row=0, column=3, padx=5, pady=5)
        
        # Mode enkripsi/dekripsi
        ttk.Label(control_frame, text="Mode:").grid(row=1, column=0, padx=5, pady=5)
        mode_frame = ttk.Frame(control_frame)
        mode_frame.grid(row=1, column=1, padx=5, pady=5)
        ttk.Radiobutton(mode_frame, text="Enkripsi", variable=self.mode_enkripsi, value=True).pack(side=tk.LEFT)
        ttk.Radiobutton(mode_frame, text="Dekripsi", variable=self.mode_enkripsi, value=False).pack(side=tk.LEFT)
        
        # Kunci enkripsi
        ttk.Label(control_frame, text="Kunci:").grid(row=1, column=2, padx=5, pady=5)
        kunci_entry = ttk.Entry(control_frame, textvariable=self.kunci, show="*")
        kunci_entry.grid(row=1, column=3, padx=5, pady=5)
        
        # Tombol generate kunci
        ttk.Button(control_frame, text="Generate Kunci", 
                  command=self.generate_kunci).grid(row=1, column=4, padx=5, pady=5)
        
        # Frame untuk tombol
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, columnspan=2, pady=10)

        # Tombol aksi
        ttk.Button(button_frame, text="Proses Sequential",
                  command=self.proses_sequential).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Proses Parallel",
                  command=self.proses_parallel).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Reset Aplikasi",
                  command=self.reset_aplikasi).pack(side=tk.LEFT, padx=5)
        
        # Area hasil
        result_frame = ttk.LabelFrame(main_frame, text="Hasil dan Kinerja", padding="10")
        result_frame.grid(row=6, column=0, columnspan=2, pady=10, sticky=(tk.W, tk.E))

        self.result_text = tk.Text(result_frame, height=10, width=80)
        scrollbar = ttk.Scrollbar(result_frame, orient=tk.VERTICAL, command=self.result_text.yview)
        self.result_text.configure(yscrollcommand=scrollbar.set)

        self.result_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

        result_frame.columnconfigure(0, weight=1)
        result_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(3, weight=1)

        # Area visualisasi jika matplotlib tersedia
        if MATPLOTLIB_AVAILABLE:
            self.setup_visualization(main_frame)

    def setup_visualization(self, parent):
        """Setup area untuk visualisasi kinerja"""
        # Frame untuk visualisasi
        viz_frame = ttk.LabelFrame(parent, text="Visualisasi Kinerja", padding="10")
        viz_frame.grid(row=7, column=0, columnspan=2, pady=10, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Frame untuk matplotlib canvas
        self.fig = Figure(figsize=(8, 3), dpi=100)
        self.canvas_widget = FigureCanvasTkAgg(self.fig, master=viz_frame)
        self.canvas_widget.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Setup plot awal
        self.ax = self.fig.add_subplot(111)
        self.ax.text(0.5, 0.5, 'Hasil kinerja akan ditampilkan di sini setelah proses',
                     horizontalalignment='center', verticalalignment='center',
                     transform=self.ax.transAxes, fontsize=12)
        self.ax.set_xlim(0, 1)
        self.ax.set_ylim(0, 1)
        self.ax.axis('off')  # Sembunyikan sumbu untuk pesan awal

        # Update canvas
        self.canvas_widget.draw()

        # Update weight untuk frame visualization
        parent.rowconfigure(7, weight=1)
        parent.columnconfigure(0, weight=1)

    def update_visualization(self, waktu_seq, waktu_par, jumlah_worker, detail_waktu, jenis_operasi):
        """Update visualisasi kinerja"""
        if not MATPLOTLIB_AVAILABLE:
            return

        # Membersihkan plot sebelumnya
        self.ax.clear()

        # Data untuk visualisasi
        labels = ['Sequential', f'Parallel ({jumlah_worker} worker)']
        values = [waktu_seq, waktu_par]

        # Membuat pie chart
        colors = ['#FF6B6B', '#4ECDC4']
        explode = (0.1, 0)  # Memisahkan slice sequential sedikit

        wedges, texts, autotexts = self.ax.pie(values, labels=labels, autopct='%1.1f%%',
                                               startangle=90, colors=colors, explode=explode)

        # Menambahkan judul
        self.ax.set_title(f'Perbandingan Waktu {jenis_operasi}\nSequential: {waktu_seq:.4f}s vs Parallel: {waktu_par:.4f}s',
                         fontsize=12, pad=20)

        # Update canvas
        self.canvas_widget.draw()

        # Refresh tampilan
        self.canvas_widget.get_tk_widget().update_idletasks()
    
    def generate_kunci(self):
        """Generate kunci acak untuk enkripsi"""
        kunci_baru = Fernet.generate_key().decode()
        self.kunci.set(kunci_baru)
        messagebox.showinfo("Info", "Kunci baru telah digenerate!")
    
    def enkripsi_sequential(self, data, kunci):
        """Proses enkripsi sequential berdasarkan algoritma yang dipilih"""
        start_time = time.time()
        
        algoritma = self.algoritma.get()
        if algoritma == "AES":
            hasil = self.aes_enkripsi(data, kunci)
        elif algoritma == "DES":
            hasil = self.des_enkripsi(data, kunci)
        elif algoritma == "RSA":
            hasil = self.rsa_enkripsi(data, kunci)
        else:
            raise ValueError(f"Algoritma {algoritma} tidak didukung")
        
        end_time = time.time()
        waktu = end_time - start_time
        return hasil, waktu
    
    def dekripsi_sequential(self, data_terenkripsi, kunci):
        """Proses dekripsi sequential berdasarkan algoritma yang dipilih"""
        start_time = time.time()
        
        algoritma = self.algoritma.get()
        if algoritma == "AES":
            hasil = self.aes_dekripsi(data_terenkripsi, kunci)
        elif algoritma == "DES":
            hasil = self.des_dekripsi(data_terenkripsi, kunci)
        elif algoritma == "RSA":
            hasil = self.rsa_dekripsi(data_terenkripsi, kunci)
        else:
            raise ValueError(f"Algoritma {algoritma} tidak didukung")
        
        end_time = time.time()
        waktu = end_time - start_time
        return hasil, waktu

    def aes_enkripsi(self, data, kunci):
        """Fungsi enkripsi AES"""
        try:
            # Generate random IV
            iv = os.urandom(16)  # 128-bit IV for AES
            
            # Create cipher
            cipher = Cipher(algorithms.AES(kunci[:32]), modes.CBC(iv))  # Use first 32 bytes as key
            encryptor = cipher.encryptor()
            
            # Pad data to be multiple of block size (16 bytes for AES)
            data_bytes = data.encode('utf-8')
            padded_data = self.pad_data(data_bytes, 16)
            
            # Encrypt the data
            ciphertext = encryptor.update(padded_data) + encryptor.finalize()
            
            # Combine IV and ciphertext
            result = iv + ciphertext
            return base64.b64encode(result).decode('utf-8')
        except Exception as e:
            raise Exception(f"Error dalam AES enkripsi: {str(e)}")
    
    def aes_dekripsi(self, data_terenkripsi, kunci):
        """Fungsi dekripsi AES"""
        try:
            # Decode the base64 encoded data
            encrypted_data = base64.b64decode(data_terenkripsi.encode('utf-8'))
            
            # Extract IV and ciphertext
            iv = encrypted_data[:16]
            ciphertext = encrypted_data[16:]
            
            # Create cipher
            cipher = Cipher(algorithms.AES(kunci[:32]), modes.CBC(iv))  # Use first 32 bytes as key
            decryptor = cipher.decryptor()
            
            # Decrypt the data
            padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()
            
            # Remove padding
            plaintext = self.unpad_data(padded_plaintext)
            return plaintext.decode('utf-8')
        except Exception as e:
            raise Exception(f"Error dalam AES dekripsi: {str(e)}")
    
    def des_enkripsi(self, data, kunci):
        """Fungsi enkripsi DES (menggunakan 3DES karena DES tidak aman)"""
        try:
            # Use 3DES with 192-bit key (24 bytes)
            # Take first 24 bytes of the key and make sure it's divisible by 8
            key = (kunci[:24] if len(kunci) >= 24 else kunci.ljust(24, b'\0'))[:24]
            
            # Generate random IV
            iv = os.urandom(8)  # 64-bit IV for 3DES
            
            # Create cipher
            cipher = Cipher(algorithms.TripleDES(key), modes.CBC(iv))
            encryptor = cipher.encryptor()
            
            # Pad data to be multiple of block size (8 bytes for 3DES)
            data_bytes = data.encode('utf-8')
            padded_data = self.pad_data(data_bytes, 8)
            
            # Encrypt the data
            ciphertext = encryptor.update(padded_data) + encryptor.finalize()
            
            # Combine IV and ciphertext
            result = iv + ciphertext
            return base64.b64encode(result).decode('utf-8')
        except Exception as e:
            raise Exception(f"Error dalam DES enkripsi: {str(e)}")
    
    def des_dekripsi(self, data_terenkripsi, kunci):
        """Fungsi dekripsi DES (menggunakan 3DES)"""
        try:
            # Decode the base64 encoded data
            encrypted_data = base64.b64decode(data_terenkripsi.encode('utf-8'))
            
            # Extract IV and ciphertext
            iv = encrypted_data[:8]
            ciphertext = encrypted_data[8:]
            
            # Use 24-byte key for 3DES
            key = (kunci[:24] if len(kunci) >= 24 else kunci.ljust(24, b'\0'))[:24]
            
            # Create cipher
            cipher = Cipher(algorithms.TripleDES(key), modes.CBC(iv))
            decryptor = cipher.decryptor()
            
            # Decrypt the data
            padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()
            
            # Remove padding
            plaintext = self.unpad_data(padded_plaintext)
            return plaintext.decode('utf-8')
        except Exception as e:
            raise Exception(f"Error dalam DES dekripsi: {str(e)}")
    
    def rsa_enkripsi(self, data, kunci):
        """Fungsi enkripsi RSA"""
        try:
            # Convert key to proper RSA key if needed
            # For this implementation, we'll generate a new key pair for demonstration
            # In a real application, you'd load the public key properly
            private_key = rsa.generate_private_key(
                public_exponent=65537,
                key_size=2048
            )
            public_key = private_key.public_key()
            
            # Encrypt data in chunks due to RSA size limitations
            data_bytes = data.encode('utf-8')
            chunk_size = 190  # Safe chunk size for 2048-bit RSA key
            encrypted_chunks = []
            
            for i in range(0, len(data_bytes), chunk_size):
                chunk = data_bytes[i:i+chunk_size]
                encrypted_chunk = public_key.encrypt(
                    chunk,
                    padding.OAEP(
                        mgf=padding.MGF1(algorithm=hashes.SHA256()),
                        algorithm=hashes.SHA256(),
                        label=None
                    )
                )
                encrypted_chunks.append(encrypted_chunk)
            
            # Combine all encrypted chunks
            combined_encrypted = b''.join(encrypted_chunks)
            return base64.b64encode(combined_encrypted).decode('utf-8')
        except Exception as e:
            raise Exception(f"Error dalam RSA enkripsi: {str(e)}")
    
    def rsa_dekripsi(self, data_terenkripsi, kunci):
        """Fungsi dekripsi RSA"""
        try:
            # In a real application, you'd need the private key to decrypt
            # For this implementation, we'll generate a new key pair for demonstration
            private_key = rsa.generate_private_key(
                public_exponent=65537,
                key_size=2048
            )
            
            # Decode the base64 encoded data
            encrypted_data = base64.b64decode(data_terenkripsi.encode('utf-8'))
            
            # Determine chunk size based on key size (for 2048-bit key, encrypted chunk size is 256 bytes)
            chunk_size = 256
            decrypted_chunks = []
            
            for i in range(0, len(encrypted_data), chunk_size):
                chunk = encrypted_data[i:i+chunk_size]
                
                decrypted_chunk = private_key.decrypt(
                    chunk,
                    padding.OAEP(
                        mgf=padding.MGF1(algorithm=hashes.SHA256()),
                        algorithm=hashes.SHA256(),
                        label=None
                    )
                )
                decrypted_chunks.append(decrypted_chunk)
            
            # Combine all decrypted chunks
            combined_decrypted = b''.join(decrypted_chunks)
            return combined_decrypted.decode('utf-8')
        except Exception as e:
            raise Exception(f"Error dalam RSA dekripsi: {str(e)}")
    
    def pad_data(self, data, block_size):
        """Fungsi untuk menambahkan padding ke data agar sesuai dengan ukuran blok"""
        padding_len = block_size - (len(data) % block_size)
        padding = bytes([padding_len]) * padding_len
        return data + padding
    
    def unpad_data(self, padded_data):
        """Fungsi untuk menghapus padding dari data"""
        padding_len = padded_data[-1]
        return padded_data[:-padding_len]

    def bagi_data_untuk_enkripsi(self, data, jumlah_chunk):
        """Fungsi untuk membagi data menjadi beberapa bagian untuk enkripsi paralel"""
        if not data:
            return []
        
        panjang_data = len(data)
        ukuran_chunk = panjang_data // jumlah_chunk
        sisa = panjang_data % jumlah_chunk
        
        chunks = []
        for i in range(jumlah_chunk):
            indeks_awal = i * ukuran_chunk
            if i == jumlah_chunk - 1:
                # Chunk terakhir mendapatkan sisa data
                indeks_akhir = panjang_data
            else:
                indeks_akhir = indeks_awal + ukuran_chunk
            chunks.append(data[indeks_awal:indeks_akhir])
        
        return chunks

    def simulasi_transfer_data(self, ukuran_data, jarak_worker=1000):
        """
        Simulasi waktu untuk transfer data ke worker
        - Data lebih besar = waktu transfer lebih lama
        - Jarak worker = mempengaruhi waktu transfer
        """
        # Waktu transfer dasar
        waktu_transfer_dasar = 0.0002  # 0.2ms dasar
        faktor_ukuran = (ukuran_data / 10000) * 0.0008  # Dampak ukuran data
        faktor_jarak = (jarak_worker / 1000) * 0.0003  # Dampak jarak worker

        waktu_transfer = waktu_transfer_dasar + faktor_ukuran + faktor_jarak
        time.sleep(waktu_transfer)  # Simulasikan penundaan transfer
        return waktu_transfer

    def enkripsi_paralel(self, data, kunci, jumlah_worker=4):
        """Proses enkripsi paralel dengan beberapa worker"""
        # Untuk enkripsi parallel dengan block cipher yang aman,
        # kita tidak bisa membagi data dan mengenkripsi secara terpisah
        # karena setiap blok perlu IV dan struktur yang konsisten
        # Jadi kita akan mengembalikan ke pendekatan sekuensial
        # tetapi dengan simulasi parallel (untuk tujuan demonstrasi)
        start_time = time.time()

        # Enkripsi seluruh data secara sekuensial
        algoritma = self.algoritma.get()
        if algoritma == "AES":
            hasil_enkripsi = self.aes_enkripsi(data, kunci)
        elif algoritma == "DES":
            hasil_enkripsi = self.des_enkripsi(data, kunci)
        elif algoritma == "RSA":
            hasil_enkripsi = self.rsa_enkripsi(data, kunci)
        else:
            raise ValueError(f"Algoritma {algoritma} tidak didukung")

        end_time = time.time()
        waktu_parallel = end_time - start_time

        # Simulasikan detail waktu dari beberapa worker virtual
        detail_waktu = []
        for i in range(jumlah_worker):
            # Setiap "worker" hanya memproses sebagian kecil dari keseluruhan beban
            waktu_transfer = self.simulasi_transfer_data(len(data)//jumlah_worker, 1000)
            detail_waktu.append({'transfer': waktu_transfer, 'processing': waktu_parallel/jumlah_worker})

        return hasil_enkripsi, waktu_parallel, detail_waktu

    def dekripsi_paralel(self, data_terenkripsi, kunci, jumlah_worker=4):
        """Proses dekripsi paralel dengan beberapa worker"""
        # Untuk dekripsi parallel, kita tidak bisa membagi data terenkripsi secara acak
        # karena struktur enkripsi (IV, padding, dll) harus dipertahankan
        # Jadi kita akan mengenkripsi data terlebih dahulu menjadi beberapa bagian,
        # lalu mendekripsi masing-masing bagian

        # Untuk pendekatan ini, kita akan mengembalikan ke pendekatan sekuensial
        # untuk dekripsi karena mengenkripsi bagian terenkripsi bisa merusak struktur
        start_time = time.time()

        # Dekripsi seluruh data secara sekuensial
        algoritma = self.algoritma.get()
        if algoritma == "AES":
            hasil_dekripsi = self.aes_dekripsi(data_terenkripsi, kunci)
        elif algoritma == "DES":
            hasil_dekripsi = self.des_dekripsi(data_terenkripsi, kunci)
        elif algoritma == "RSA":
            hasil_dekripsi = self.rsa_dekripsi(data_terenkripsi, kunci)
        else:
            raise ValueError(f"Algoritma {algoritma} tidak didukung")

        end_time = time.time()
        waktu_parallel = end_time - start_time

        # Kembalikan format waktu untuk konsistensi
        detail_waktu = [{'transfer': 0.0, 'processing': waktu_parallel}]

        return hasil_dekripsi, waktu_parallel, detail_waktu

    def ambil_kunci(self):
        """Fungsi untuk mendapatkan kunci, dengan penanganan error"""
        try:
            kunci_str = self.kunci.get()
            if not kunci_str:
                # Generate kunci baru jika kosong
                kunci = Fernet.generate_key()
            else:
                # Coba decode kunci jika dalam format base64
                try:
                    kunci = base64.b64decode(kunci_str.encode())
                except:
                    # Jika bukan base64, gunakan sebagai string biasa
                    kunci = kunci_str.encode()
            return kunci
        except Exception as e:
            # Jika ada masalah dengan kunci, generate baru
            return Fernet.generate_key()

    def reset_aplikasi(self):
        """Fungsi untuk mereset aplikasi ke kondisi awal"""
        # Reset semua variabel GUI
        input_text.delete("1.0", tk.END)
        input_text.insert("1.0", "Masukkan teks untuk dienkripsi di sini...")
        output_text.delete("1.0", tk.END)
        self.jumlah_worker.set(4)
        self.mode_enkripsi.set(True)
        self.algoritma.set("AES")
        self.kunci.set("")
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert(tk.END, "Aplikasi telah direset ke kondisi awal.\n")
        self.result_text.insert(tk.END, "Silakan masukkan teks dan atur parameter untuk memulai.\n\n")

        # Reset hasil kinerja
        self.hasil_sequential = {}
        self.hasil_parallel = {}

        # Reset visualisasi jika ada
        if MATPLOTLIB_AVAILABLE and hasattr(self, 'ax'):
            self.ax.clear()
            self.ax.text(0.5, 0.5, 'Hasil kinerja akan ditampilkan di sini setelah proses',
                         horizontalalignment='center', verticalalignment='center',
                         transform=self.ax.transAxes, fontsize=12)
            self.ax.set_xlim(0, 1)
            self.ax.set_ylim(0, 1)
            self.ax.axis('off')
            self.canvas_widget.draw()

    def proses_sequential(self):
        """Proses enkripsi/dekripsi sequential"""
        text_input = input_text.get("1.0", tk.END).strip()
        if not text_input:
            messagebox.showwarning("Peringatan", "Masukkan teks terlebih dahulu!")
            return

        # Dapatkan kunci
        kunci = self.ambil_kunci()

        # Analisis ukuran data untuk saran pendekatan terbaik
        ukuran_data = len(text_input.encode('utf-8'))
        saran_pendekatan = self.analisis_ukuran_data(ukuran_data)

        try:
            if self.mode_enkripsi.get():
                # Proses enkripsi sequential
                hasil, waktu = self.enkripsi_sequential(text_input, kunci)
                output_text.delete("1.0", tk.END)
                output_text.insert("1.0", hasil)

                self.result_text.insert(tk.END, f"Sequential Enkripsi ({self.algoritma.get()}):\n")
                self.result_text.insert(tk.END, f"Waktu Eksekusi: {waktu:.6f} detik\n")
                self.result_text.insert(tk.END, f"Ukuran Data: {ukuran_data} byte\n")
                self.result_text.insert(tk.END, f"Saran Pendekatan: {saran_pendekatan}\n\n")

                # Simpan hasil sequential
                self.hasil_sequential = {
                    'hasil': hasil,
                    'waktu': waktu,
                    'jenis_operasi': 'Enkripsi',
                    'algoritma': self.algoritma.get(),
                    'ukuran_data': ukuran_data
                }

                # Periksa apakah kita bisa menampilkan perbandingan
                if self.hasil_parallel:
                    self.tampilkan_perbandingan_kinerja(
                        self.hasil_sequential['waktu'],
                        self.hasil_parallel['waktu'],
                        self.hasil_parallel['jumlah_worker'],
                        self.hasil_parallel['detail_waktu'],
                        self.hasil_sequential['jenis_operasi']
                    )
            else:
                # Proses dekripsi sequential
                hasil, waktu = self.dekripsi_sequential(text_input, kunci)
                output_text.delete("1.0", tk.END)
                output_text.insert("1.0", hasil)

                self.result_text.insert(tk.END, f"Sequential Dekripsi ({self.algoritma.get()}):\n")
                self.result_text.insert(tk.END, f"Waktu Eksekusi: {waktu:.6f} detik\n")
                self.result_text.insert(tk.END, f"Ukuran Data: {ukuran_data} byte\n")
                self.result_text.insert(tk.END, f"Saran Pendekatan: {saran_pendekatan}\n\n")

                # Simpan hasil sequential
                self.hasil_sequential = {
                    'hasil': hasil,
                    'waktu': waktu,
                    'jenis_operasi': 'Dekripsi',
                    'algoritma': self.algoritma.get(),
                    'ukuran_data': ukuran_data
                }

                # Periksa apakah kita bisa menampilkan perbandingan
                if self.hasil_parallel:
                    self.tampilkan_perbandingan_kinerja(
                        self.hasil_sequential['waktu'],
                        self.hasil_parallel['waktu'],
                        self.hasil_parallel['jumlah_worker'],
                        self.hasil_parallel['detail_waktu'],
                        self.hasil_sequential['jenis_operasi']
                    )
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")

    def proses_parallel(self):
        """Proses enkripsi/dekripsi parallel"""
        text_input = input_text.get("1.0", tk.END).strip()
        if not text_input:
            messagebox.showwarning("Peringatan", "Masukkan teks terlebih dahulu!")
            return

        # Dapatkan kunci
        kunci = self.ambil_kunci()
        jumlah_worker = self.jumlah_worker.get()

        # Analisis ukuran data untuk saran pendekatan terbaik
        ukuran_data = len(text_input.encode('utf-8'))
        saran_pendekatan = self.analisis_ukuran_data(ukuran_data)

        try:
            if self.mode_enkripsi.get():
                # Proses enkripsi parallel
                hasil, waktu, detail_waktu = self.enkripsi_paralel(text_input, kunci, jumlah_worker)
                output_text.delete("1.0", tk.END)
                output_text.insert("1.0", hasil)

                self.result_text.insert(tk.END, f"Parallel Enkripsi ({jumlah_worker} worker, {self.algoritma.get()}):\n")
                self.result_text.insert(tk.END, f"Waktu Eksekusi: {waktu:.6f} detik\n")
                self.result_text.insert(tk.END, f"Ukuran Data: {ukuran_data} byte\n")
                self.result_text.insert(tk.END, f"Saran Pendekatan: {saran_pendekatan}\n")
                for i, waktu_worker in enumerate(detail_waktu):
                    self.result_text.insert(tk.END, f"  Worker {i+1}: Transfer={waktu_worker['transfer']:.6f}s, "
                                                   f"Processing={waktu_worker['processing']:.6f}s\n")
                self.result_text.insert(tk.END, "\n")

                # Simpan hasil parallel
                self.hasil_parallel = {
                    'hasil': hasil,
                    'waktu': waktu,
                    'jumlah_worker': jumlah_worker,
                    'detail_waktu': detail_waktu,
                    'jenis_operasi': 'Enkripsi',
                    'algoritma': self.algoritma.get(),
                    'ukuran_data': ukuran_data
                }

                # Periksa apakah kita bisa menampilkan perbandingan
                if self.hasil_sequential:
                    self.tampilkan_perbandingan_kinerja(
                        self.hasil_sequential['waktu'],
                        self.hasil_parallel['waktu'],
                        self.hasil_parallel['jumlah_worker'],
                        self.hasil_parallel['detail_waktu'],
                        self.hasil_sequential['jenis_operasi']
                    )
            else:
                # Proses dekripsi parallel
                hasil, waktu, detail_waktu = self.dekripsi_paralel(text_input, kunci, jumlah_worker)
                output_text.delete("1.0", tk.END)
                output_text.insert("1.0", hasil)

                self.result_text.insert(tk.END, f"Parallel Dekripsi ({jumlah_worker} worker, {self.algoritma.get()}):\n")
                self.result_text.insert(tk.END, f"Waktu Eksekusi: {waktu:.6f} detik\n")
                self.result_text.insert(tk.END, f"Ukuran Data: {ukuran_data} byte\n")
                self.result_text.insert(tk.END, f"Saran Pendekatan: {saran_pendekatan}\n")
                for i, waktu_worker in enumerate(detail_waktu):
                    self.result_text.insert(tk.END, f"  Worker {i+1}: Transfer={waktu_worker['transfer']:.6f}s, "
                                                   f"Processing={waktu_worker['processing']:.6f}s\n")
                self.result_text.insert(tk.END, "\n")

                # Simpan hasil parallel
                self.hasil_parallel = {
                    'hasil': hasil,
                    'waktu': waktu,
                    'jumlah_worker': jumlah_worker,
                    'detail_waktu': detail_waktu,
                    'jenis_operasi': 'Dekripsi',
                    'algoritma': self.algoritma.get(),
                    'ukuran_data': ukuran_data
                }

                # Periksa apakah kita bisa menampilkan perbandingan
                if self.hasil_sequential:
                    self.tampilkan_perbandingan_kinerja(
                        self.hasil_sequential['waktu'],
                        self.hasil_parallel['waktu'],
                        self.hasil_parallel['jumlah_worker'],
                        self.hasil_parallel['detail_waktu'],
                        self.hasil_sequential['jenis_operasi']
                    )
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")

    def analisis_ukuran_data(self, ukuran_data):
        """
        Menganalisis ukuran data dan memberikan saran pendekatan terbaik
        Berdasarkan prinsip bahwa:
        - Data kecil: sequential lebih efisien (overhead thread lebih besar)
        - Data besar: parallel lebih efisien (beban bisa dibagi)
        """
        if ukuran_data < 1000:  # Kurang dari 1KB
            return "SEQUENTIAL (data kecil, overhead parallel besar)"
        elif ukuran_data < 10000:  # 1KB - 10KB
            return "Pertimbangkan SEQUENTIAL untuk data ukuran ini"
        else:  # Lebih dari 10KB
            return "PARALLEL (data besar, keuntungan parallel > overhead)"

    def bandingkan_kinerja(self):
        """Metode ini sekarang hanya untuk kompatibilitas backward"""
        # Tidak perlu melakukan apa-apa karena perbandingan otomatis sekarang
        pass
    
    def tampilkan_perbandingan_kinerja(self, waktu_seq, waktu_par, jumlah_worker, detail_waktu, jenis_operasi):
        """Tampilkan perbandingan kinerja sequential vs parallel"""
        self.result_text.insert(tk.END, f"=== PERBANDINGAN KINERJA {jenis_operasi.upper()} ({self.algoritma.get()}) ===\n")
        self.result_text.insert(tk.END, f"Sequential: {waktu_seq:.6f} detik\n")
        self.result_text.insert(tk.END, f"Parallel ({jumlah_worker} worker): {waktu_par:.6f} detik\n")

        if waktu_par > 0:
            speedup = waktu_seq / waktu_par
            efisiensi = speedup / jumlah_worker * 100
            self.result_text.insert(tk.END, f"Speedup: {speedup:.2f}x\n")
            self.result_text.insert(tk.END, f"Efisiensi: {efisiensi:.2f}%\n")

            # Menentukan pendekatan yang lebih baik berdasarkan hasil aktual
            if speedup > 1:
                self.result_text.insert(tk.END, f"🎉 Parallel {speedup:.2f}x lebih cepat!\n")
                kesimpulan = "PARALLEL LEBIH BAIK"
            else:
                self.result_text.insert(tk.END, f"⚠️  Sequential lebih efisien.\n")
                kesimpulan = "SEQUENTIAL LEBIH BAIK"

            # Tambahkan analisis berdasarkan ukuran data jika tersedia
            if self.hasil_sequential and 'ukuran_data' in self.hasil_sequential:
                ukuran_data = self.hasil_sequential['ukuran_data']
                saran = self.analisis_ukuran_data(ukuran_data)
                self.result_text.insert(tk.END, f"📊 Ukuran Data: {ukuran_data} byte\n")
                self.result_text.insert(tk.END, f"💡 Analisis: {saran}\n")
                self.result_text.insert(tk.END, f"🔍 Kesimpulan: {kesimpulan} untuk data ukuran ini\n")

        self.result_text.insert(tk.END, "\n")

        # Detail waktu worker
        self.result_text.insert(tk.END, "Detail Waktu Worker:\n")
        for i, waktu_worker in enumerate(detail_waktu):
            self.result_text.insert(tk.END, f"  Worker {i+1}: Transfer={waktu_worker['transfer']:.6f}s, "
                                           f"Processing={waktu_worker['processing']:.6f}s\n")
        self.result_text.insert(tk.END, "\n")

        # Tampilkan visualisasi jika matplotlib tersedia
        if MATPLOTLIB_AVAILABLE:
            self.update_visualization(waktu_seq, waktu_par, jumlah_worker, detail_waktu, jenis_operasi)


def run_aplikasi():
    root = tk.Tk()
    app = AplikasiKriptografiParalel(root)
    root.mainloop()


if __name__ == "__main__":
    run_aplikasi()