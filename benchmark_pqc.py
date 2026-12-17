import time
import matplotlib.pyplot as plt
from kyber_py.ml_kem import ML_KEM_768
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization

print("=== BENCHMARK: RSA-2048 (Klasik) vs ML-KEM-768 (PQC) ===\n")

# --- 1. UJI RSA-2048 ---
t0 = time.perf_counter()
rsa_priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)
rsa_pub = rsa_priv.public_key()
rsa_keygen_ms = (time.perf_counter() - t0) * 1000

rsa_pub_bytes = rsa_pub.public_bytes(
    encoding=serialization.Encoding.DER,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)

t0 = time.perf_counter()
pesan_rahasia = b"KunciRahasia32ByteUntukAES256!!!"
rsa_ct = rsa_pub.encrypt(
    pesan_rahasia,
    padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()), algorithm=hashes.SHA256(), label=None)
)
rsa_enc_ms = (time.perf_counter() - t0) * 1000

t0 = time.perf_counter()
_ = rsa_priv.decrypt(
    rsa_ct,
    padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()), algorithm=hashes.SHA256(), label=None)
)
rsa_dec_ms = (time.perf_counter() - t0) * 1000

# --- 2. UJI ML-KEM-768 ---
t0 = time.perf_counter()
kem_pub, kem_priv = ML_KEM_768.keygen()
kem_keygen_ms = (time.perf_counter() - t0) * 1000

t0 = time.perf_counter()
_, kem_ct = ML_KEM_768.encaps(kem_pub)
kem_enc_ms = (time.perf_counter() - t0) * 1000

t0 = time.perf_counter()
_ = ML_KEM_768.decaps(kem_priv, kem_ct)
kem_dec_ms = (time.perf_counter() - t0) * 1000

# --- 3. TAMPILKAN HASIL DI TERMINAL ---
print(f"{'Metrik':<25} | {'RSA-2048':<15} | {'ML-KEM-768':<15}")
print("-" * 60)
print(f"{'Ukuran Kunci Publik':<25} | {len(rsa_pub_bytes)} bytes{'':<6} | {len(kem_pub)} bytes")
print(f"{'Ukuran Paket Terkunci':<25} | {len(rsa_ct)} bytes{'':<6} | {len(kem_ct)} bytes")
print(f"{'Waktu Keygen (ms)':<25} | {rsa_keygen_ms:.2f} ms{'':<8} | {kem_keygen_ms:.2f} ms")
print(f"{'Waktu Encrypt/Encaps (ms)':<25} | {rsa_enc_ms:.2f} ms{'':<8} | {kem_enc_ms:.2f} ms")
print(f"{'Waktu Decrypt/Decaps (ms)':<25} | {rsa_dec_ms:.2f} ms{'':<8} | {kem_dec_ms:.2f} ms")

# --- 4. BUAT GRAFIK VISUAL ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
fig.suptitle("Perbandingan RSA-2048 (Klasik) vs ML-KEM-768 (PQC)", fontsize=13, fontweight="bold")

# Grafik 1: Ukuran Data (Bytes)
label_ukuran = ["Kunci Publik", "Paket Terkunci"]
rsa_ukuran = [len(rsa_pub_bytes), len(rsa_ct)]
kem_ukuran = [len(kem_pub), len(kem_ct)]

x = [0, 1]
w = 0.35
b1 = ax1.bar([i - w/2 for i in x], rsa_ukuran, w, label="RSA-2048", color="#4C72B0")
b2 = ax1.bar([i + w/2 for i in x], kem_ukuran, w, label="ML-KEM-768", color="#55A868")
ax1.set_xticks(x)
ax1.set_xticklabels(label_ukuran)
ax1.set_ylabel("Ukuran (Bytes)")
ax1.set_title("Perbandingan Ukuran Data")
ax1.legend()
ax1.bar_label(b1, padding=2)
ax1.bar_label(b2, padding=2)

# Grafik 2: Waktu Eksekusi (ms)
label_waktu = ["Keygen", "Encaps/Enc", "Decaps/Dec"]
rsa_waktu = [rsa_keygen_ms, rsa_enc_ms, rsa_dec_ms]
kem_waktu = [kem_keygen_ms, kem_enc_ms, kem_dec_ms]

x2 = [0, 1, 2]
b3 = ax2.bar([i - w/2 for i in x2], rsa_waktu, w, label="RSA-2048", color="#4C72B0")
b4 = ax2.bar([i + w/2 for i in x2], kem_waktu, w, label="ML-KEM-768", color="#55A868")
ax2.set_xticks(x2)
ax2.set_xticklabels(label_waktu)
ax2.set_ylabel("Waktu (milidetik)")
ax2.set_title("Perbandingan Kecepatan (Makin kecil = Makin cepat)")
ax2.legend()
ax2.bar_label(b3, fmt="%.1f", padding=2)
ax2.bar_label(b4, fmt="%.1f", padding=2)

plt.tight_layout()
plt.savefig("hasil_benchmark_pqc.png", dpi=150)
print("\n[OK] Grafik berhasil disimpan sebagai 'hasil_benchmark_pqc.png'!")
plt.show()