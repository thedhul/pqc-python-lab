import os
from kyber_py.ml_kem import ML_KEM_768
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

print("=== SIMULASI CHAT TAHAN-KUANTUM (ML-KEM-768 + AES-256) ===\n")

# --- TAHAP 1: TUKAR KUNCI PAKAI PQC (ML-KEM-768) ---
# Ani bikin gembok terbuka (publik) & anak kunci (privat)
kunci_publik_ani, kunci_privat_ani = ML_KEM_768.keygen()

# Budi bikin kunci rahasia bersama & membungkusnya pakai gembok Ani
rahasia_budi, paket_terkunci = ML_KEM_768.encaps(kunci_publik_ani)

# Ani membuka paket untuk mendapatkan kunci rahasia yang sama persis
rahasia_ani = ML_KEM_768.decaps(kunci_privat_ani, paket_terkunci)

assert rahasia_budi == rahasia_ani, "Kunci tidak cocok!"
print("[OK] Kunci rahasia berhasil disepakati (ML-KEM-768)\n")

# --- TAHAP 2: BUDI MENGIRIM PESAN RAHASIA ---
pesan_asli = "Halo Ani, password WiFi kantor yang baru: KopiRumi2026!"
print("1. Pesan asli dari Budi :", pesan_asli)

# Budi mengunci pesan pakai AES-256 dengan kunci rahasia PQC tadi
aes_budi = AESGCM(rahasia_budi)
nonce = os.urandom(12)  # angka acak unik agar pesan yang sama tetap beda hasil enkripsinya
pesan_terenkripsi = aes_budi.encrypt(nonce, pesan_asli.encode(), None)

print("2. Dikirim lewat internet:", pesan_terenkripsi.hex()[:48], "...")
print("   (Kalau disadap hacker/komputer kuantum, isinya cuma teks acak di atas!)\n")

# --- TAHAP 3: ANI MEMBUKA PESAN ---
aes_ani = AESGCM(rahasia_ani)
pesan_terbuka = aes_ani.decrypt(nonce, pesan_terenkripsi, None).decode()

print("3. Pesan dibuka oleh Ani :", pesan_terbuka)