# 🔐 Post-Quantum Cryptography (PQC) Lab — Python Experiments

Eksperimen praktis dan *benchmarking* standar kriptografi tahan-kuantum (**NIST PQC Standards**) menggunakan Python untuk memahami transisi dari enkripsi klasik (**RSA-2048**) menuju enkripsi masa depan (**ML-KEM** & **ML-DSA**).

## 📁 Daftar Eksperimen

1. **`tes_pqc.py` — Uji Dasar Pertukaran Kunci (ML-KEM-768)**
   * Implementasi dasar *Key Encapsulation Mechanism* (KEM) antara dua pihak (Ani & Budi) menggunakan standar **ML-KEM-768** (`kyber-py`).
   * Memverifikasi kesamaan *shared secret* (32 bytes) serta memeriksa ukuran *public key* (1.184 bytes) dan *ciphertext* (1.088 bytes).

2. **`chat_pqc.py` — Simulasi Enkripsi Pesan End-to-End (ML-KEM-768 + AES-256-GCM)**
   * Simulasi alur kerja keamanan modern (mirip Signal / iMessage / TLS):
     * **ML-KEM-768** digunakan untuk menyepakati kunci rahasia secara aman.
     * **AES-256-GCM** digunakan untuk mengenkripsi dan mendekripsi isi pesan teks menggunakan kunci rahasia tersebut.

3. **`sign_pqc.py` — Tanda Tangan Digital Tahan-Kuantum (ML-DSA-44)**
   * Implementasi tanda tangan digital menggunakan standar **ML-DSA-44** (`dilithium-py`).
   * Menguji verifikasi pesan asli (**Valid / `True`**) dan mendeteksi upaya manipulasi pesan oleh penyerang (**Tidak Valid / `False`**).

4. **`benchmark_pqc.py` — Perbandingan Performa: RSA-2048 vs ML-KEM-768**
   * Mengukur perbandingan ukuran data (bytes) dan waktu eksekusi (milidetik) antara algoritma klasik dan PQC, lengkap dengan visualisasi grafik.

## 📊 Hasil Benchmark (RSA-2048 vs ML-KEM-768)

Pengujian dijalankan secara lokal menggunakan Python 3.15 di Windows:

| Metrik | RSA-2048 (Klasik) | ML-KEM-768 (PQC) |
| :--- | :--- | :--- |
| **Ukuran Kunci Publik** | 294 bytes | 1.184 bytes |
| **Ukuran Paket Terkunci** | 256 bytes | 1.088 bytes |
| **Waktu Keygen** | 150,95 ms | 3,89 ms |
| **Waktu Encrypt / Encaps** | 7,91 ms | 5,16 ms |
| **Waktu Decrypt / Decaps** | 1,67 ms | 6,12 ms |

![Hasil Benchmark RSA-2048 vs ML-KEM-768](hasil_benchmark_pqc.png)

### 💡 Kesimpulan Utama
* **Trade-off Ukuran Data:** Kunci publik dan *ciphertext* pada **ML-KEM-768** sekitar **4x lebih besar** dibandingkan **RSA-2048**. Hal ini menjadi pertimbangan penting bagi infrastruktur jaringan dan perangkat lama saat migrasi ke PQC.
* **Keunggulan Kecepatan:** Meskipun diuji menggunakan implementasi Python murni, proses *Keygen* pada **ML-KEM-768** tercatat jauh lebih cepat (**3,89 ms** vs **150,95 ms** pada RSA-2048).

## 🚀 Cara Menjalankan di Lokal

1. Instal semua *library* yang dibutuhkan:
   ```bash
   pip install kyber-py dilithium-py cryptography matplotlib