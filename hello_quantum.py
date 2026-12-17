import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

print("=== SIMULASI KOMPUTER KUANTUM PERTAMA (BELL STATE) ===\n")

# 1. Buat sirkuit kuantum dengan 2 Qubit dan 2 Bit klasik (untuk hasil ukur)
qc = QuantumCircuit(2, 2)

# 2. Masukkan Qubit 0 ke kondisi SUPERPOSISI (50/50 antara 0 dan 1)
qc.h(0)

# 3. Ikat (ENTANGLE) Qubit 0 dengan Qubit 1
qc.cx(0, 1)

# 4. Ukur kedua Qubit
qc.measure([0, 1], [0, 1])

# Tampilkan gambar skema sirkuit di terminal
print("Gambar Sirkuit Kuantum:")
print(qc.draw(output="text"))
print("-" * 40)

# 5. Jalankan di simulator komputer kuantum sebanyak 1000 kali (shots)
simulator = AerSimulator()
compiled_circuit = transpile(qc, simulator)
job = simulator.run(compiled_circuit, shots=1000)
hasil = job.result().get_counts()

print(f"\nHasil 1.000 kali pengukuran Qubit: {hasil}")
print("-> Perhatikan: hanya muncul '00' dan '11' (sekitar 50% / 50%)!")

# 6. Simpan grafik histogram
plt.figure(figsize=(6, 4))
plt.bar(hasil.keys(), hasil.values(), color=["#4C72B0", "#55A868"], width=0.5)
plt.title("Hasil Pengukuran Bell State (1000 Shots)")
plt.xlabel("State Qubit")
plt.ylabel("Jumlah Kemunculan")
for k, v in hasil.items():
    plt.text(k, v + 15, str(v), ha="center", fontweight="bold")
plt.ylim(0, max(hasil.values()) + 100)
plt.tight_layout()
plt.savefig("hasil_bell_state.png", dpi=150)
print("[OK] Grafik tersimpan sebagai 'hasil_bell_state.png'!")
plt.show()