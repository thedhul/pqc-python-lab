from dilithium_py.ml_dsa import ML_DSA_44

print("=== SIMULASI TANDA TANGAN DIGITAL TAHAN-KUANTUM (ML-DSA-44) ===\n")

# 1. Budi membuat Kunci Publik (untuk verifikasi) & Kunci Privat (untuk tanda tangan)
kunci_publik_budi, kunci_privat_budi = ML_DSA_44.keygen()

# 2. Budi menulis pesan penting dan menandatanganinya pakai Kunci Privat
pesan_asli = b"Transfer Rp 1.000.000 ke rekening Ani."
tanda_tangan = ML_DSA_44.sign(kunci_privat_budi, pesan_asli)

print("1. Pesan asli dari Budi :", pesan_asli.decode())
print("2. Ukuran tanda tangan  :", len(tanda_tangan), "bytes")
print("3. Contoh tanda tangan  :", tanda_tangan.hex()[:36], "...\n")

# 3. Ani mengecek keaslian pesan asli memakai Kunci Publik Budi
cek_asli = ML_DSA_44.verify(kunci_publik_budi, pesan_asli, tanda_tangan)
print("4. Cek pesan ASLI   -> Apakah valid?", cek_asli)

# 4. Skenario HACKER: Ubah nominal uang di tengah jalan!
pesan_palsu = b"Transfer Rp 9.000.000 ke rekening Hacker."
cek_palsu = ML_DSA_44.verify(kunci_publik_budi, pesan_palsu, tanda_tangan)
print("5. Cek pesan PALSU  -> Apakah valid?", cek_palsu)