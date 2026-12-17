# 🔐 Quantum Computing & Post-Quantum Cryptography (PQC) Lab

Eksperimen praktis dan *benchmarking* seputar **Komputasi Kuantum (Qiskit)** dan standar kriptografi tahan-kuantum (**NIST PQC Standards**) menggunakan Python untuk memahami cara kerja Qubit serta transisi dari enkripsi klasik (**RSA-2048 / X25519**) menuju enkripsi masa depan (**ML-KEM**, **ML-DSA**, dan **Hybrid PQC**).

## 📁 Daftar Eksperimen

### 1. Post-Quantum Cryptography (PQC Dasar)
* **`tes_pqc.py` — Uji Dasar Pertukaran Kunci (ML-KEM-768)**
  * Implementasi *Key Encapsulation Mechanism* (KEM) antara Ani & Budi menggunakan standar **ML-KEM-768** (`kyber-py`).
  * Memverifikasi kesamaan *shared secret* (32 bytes) serta memeriksa ukuran *public key* (1.184 bytes) dan *ciphertext* (1.088 bytes).
* **`chat_pqc.py` — Simulasi Enkripsi Pesan End-to-End (ML-KEM-768 + AES-256-GCM)**
  * Simulasi alur keamanan modern: **ML-KEM-768** untuk menyepakati kunci rahasia, lalu **AES-256-GCM** untuk mengenkripsi dan mendekripsi isi pesan.
* **`sign_pqc.py` — Tanda Tangan Digital Tahan-Kuantum (ML-DSA-44)**
  * Implementasi tanda tangan digital menggunakan **ML-DSA-44** (`dilithium-py`) untuk memvalidasi pesan asli (`True`) dan mendeteksi manipulasi data (`False`).
* **`benchmark_pqc.py` — Perbandingan Performa: RSA-2048 vs ML-KEM-768**
  * Mengukur perbandingan ukuran data (bytes) dan waktu eksekusi (milidetik) lengkap dengan grafik visual.

### 2. Hybrid PQC (Standar Industri Saat Ini)
* **`hybrid_pqc.py` — Hybrid Key Exchange (X25519 + ML-KEM-768 + HKDF + AES-256-GCM)**
  * Menggabungkan enkripsi klasik (**X25519**) dan PQC (**ML-KEM-768**) menggunakan **HKDF-SHA256**—pendekatan "sabuk pengaman ganda" yang digunakan oleh browser dan layanan *cloud* modern (Chrome, Cloudflare, Signal).

### 3. Simulasi Komputer Kuantum (Qiskit)
* **`hello_quantum.py` — Quantum Entanglement (Bell State)**
  * Membuat sirkuit 2-qubit menggunakan gerbang *Hadamard* (superposisi) dan *CNOT* (entanglement) yang dijalankan 1.000 *shots* di simulator `qiskit-aer`.
  * Hasil: `00` (504 kali) dan `11` (496 kali) — membuktikan keterikatan antar-qubit.
* **`grover_mini.py` — Grover's Algorithm (2 Qubit)**
  * Simulasi pencarian kuantum (*Oracle* + *Diffuser*) untuk menemukan target tersembunyi `'11'` dari 4 kemungkinan dalam 1 iterasi dengan akurasi **100% (`11`: 1.000/1.000)**.

## 📊 Hasil Benchmark & Visualisasi

### RSA-2048 vs ML-KEM-768
| Metrik | RSA-2048 (Klasik) | ML-KEM-768 (PQC) |
| :--- | :--- | :--- |
| **Ukuran Kunci Publik** | 294 bytes | 1.184 bytes |
| **Ukuran Paket Terkunci** | 256 bytes | 1.088 bytes |
| **Waktu Keygen** | 150,95 ms | 3,89 ms |
| **Waktu Encrypt / Encaps** | 7,91 ms | 5,16 ms |
| **Waktu Decrypt / Decaps** | 1,67 ms | 6,12 ms |

![Hasil Benchmark RSA-2048 vs ML-KEM-768](hasil_benchmark_pqc.png)

### Quantum Entanglement (Bell State)
![Hasil Bell State](hasil_bell_state.png)

### Grover's Algorithm (Target: '11')
![Hasil Grover](hasil_grover.png)

## 🚀 Cara Menjalankan di Lokal

1. Instal semua *library* yang dibutuhkan:
   ```bash
   pip install kyber-py dilithium-py cryptography matplotlib qiskit qiskit-aer
