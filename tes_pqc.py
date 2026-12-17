from kyber_py.ml_kem import ML_KEM_768

print("Menguji algoritma PQC: ML-KEM-768 (Python Murni)\n" + "-"*45)

# 1. Ani bikin kunci publik & privat
kunci_publik_ani, kunci_privat_ani = ML_KEM_768.keygen()

# 2. Budi bikin rahasia bersama & menguncinya pakai kunci publik Ani
rahasia_budi, paket_terkunci = ML_KEM_768.encaps(kunci_publik_ani)

# 3. Ani buka paket terkunci pakai kunci privat miliknya
rahasia_ani = ML_KEM_768.decaps(kunci_privat_ani, paket_terkunci)

print("1. Apakah kunci rahasia Ani & Budi cocok?", rahasia_ani == rahasia_budi)
print("2. Ukuran Kunci Publik  :", len(kunci_publik_ani), "bytes")
print("3. Ukuran Paket Terkunci:", len(paket_terkunci), "bytes")
print("4. Contoh isi rahasia   :", rahasia_ani.hex()[:24], "...")