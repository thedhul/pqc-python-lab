import os
from kyber_py.ml_kem import ML_KEM_768
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def gabungkan_kunci(rahasia_klasik: bytes, rahasia_pqc: bytes) -> bytes:
    """Menggabungkan rahasia X25519 + ML-KEM-768 memakai HKDF-SHA256."""
    gabungan = rahasia_klasik + rahasia_pqc
    hkdf = HKDF(
        algorithm=hashes.SHA256(),
        length=32,  # 32 bytes = 256-bit untuk AES-256
        salt=None,
        info=b"Hybrid-X25519-ML-KEM-768-KeyExchange",
    )
    return hkdf.derive(gabungan)

print("=== SIMULASI HYBRID PQC (X25519 + ML-KEM-768 + AES-256) ===\n")

# --- TAHAP 1: ANI MEMBUAT 2 PASANG KUNCI (KLASIK & PQC) ---
ani_x25519_priv = x25519.X25519PrivateKey.generate()
ani_x25519_pub = ani_x25519_priv.public_key()

ani_pqc_pub, ani_pqc_priv = ML_KEM_768.keygen()

# --- TAHAP 2: BUDI MELAKUKAN PERTUKARAN KUNCI HYBRID ---
# A. Sisi Klasik (X25519)
budi_x25519_priv = x25519.X25519PrivateKey.generate()
budi_x25519_pub = budi_x25519_priv.public_key()
rahasia_klasik_budi = budi_x25519_priv.exchange(ani_x25519_pub)

# B. Sisi PQC (ML-KEM-768)
rahasia_pqc_budi, paket_pqc = ML_KEM_768.encaps(ani_pqc_pub)

# C. Gabungkan jadi 1 Kunci Hybrid Super Kuat
kunci_hybrid_budi = gabungkan_kunci(rahasia_klasik_budi, rahasia_pqc_budi)

# --- TAHAP 3: ANI MEMBUKA & MENGGABUNGKAN KUNCI YANG SAMA ---
rahasia_klasik_ani = ani_x25519_priv.exchange(budi_x25519_pub)
rahasia_pqc_ani = ML_KEM_768.decaps(ani_pqc_priv, paket_pqc)

kunci_hybrid_ani = gabungkan_kunci(rahasia_klasik_ani, rahasia_pqc_ani)

print("1. Rahasia Klasik (X25519) cocok?   :", rahasia_klasik_ani == rahasia_klasik_budi)
print("2. Rahasia PQC (ML-KEM-768) cocok?  :", rahasia_pqc_ani == rahasia_pqc_budi)
print("3. Kunci HYBRID akhir cocok?        :", kunci_hybrid_ani == kunci_hybrid_budi)
print("   Contoh Kunci Hybrid (AES-256)    :", kunci_hybrid_ani.hex()[:32], "...\n")

# --- TAHAP 4: UJI KIRIM PESAN PAKAI KUNCI HYBRID ---
pesan = "Pesan rahasia kelas produksi: dilindungi X25519 + ML-KEM-768!"
nonce = os.urandom(12)

ciphertext = AESGCM(kunci_hybrid_budi).encrypt(nonce, pesan.encode(), None)
plaintext = AESGCM(kunci_hybrid_ani).decrypt(nonce, ciphertext, None).decode()

print("4. Pesan asli Budi :", pesan)
print("5. Terenkripsi     :", ciphertext.hex()[:40], "...")
print("6. Dibuka oleh Ani :", plaintext)