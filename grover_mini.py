import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

print("=== SIMULASI GROVER'S ALGORITHM (2 QUBIT — CARI '11') ===\n")

# 1. Buat sirkuit 2 Qubit dan 2 Bit klasik
qc = QuantumCircuit(2, 2)

# --- LANGKAH A: SUPERPOSISI AWAL ---
# Semua 4 kemungkinan (00, 01, 10, 11) punya peluang sama: 25%
qc.h([0, 1])
qc.barrier()

# --- LANGKAH B: ORACLE (Menandai target '11') ---
# Gerbang CZ (Controlled-Z) membalik fase khusus untuk state |11>
qc.cz(0, 1)
qc.barrier()

# --- LANGKAH C: DIFFUSER (Memperbesar peluang target) ---
qc.h([0, 1])
qc.z([0, 1])
qc.cz(0, 1)
qc.h([0, 1])
qc.barrier()

# --- LANGKAH D: UKUR ---
qc.measure([0, 1], [0, 1])

# Tampilkan skema sirkuit di terminal
print("Gambar Sirkuit Grover:")
print(qc.draw(output="text"))
print("-" * 45)

# 2. Jalankan di simulator sebanyak 1000 kali (shots)
simulator = AerSimulator()
compiled = transpile(qc, simulator)
job = simulator.run(compiled, shots=1000)
hasil = job.result().get_counts()

print(f"\nTarget tersembunyi : '11'")
print(f"Hasil 1.000 kali ukur: {hasil}")
print("-> Luar biasa! Dari 4 kemungkinan, Grover langsung menemukan '11' dengan akurasi ~100% dalam 1 iterasi!")

# 3. Simpan grafik hasil
state_semua = ["00", "01", "10", "11"]
nilai_semua = [hasil.get(s, 0) for s in state_semua]
warna = ["#4C72B0" if s != "11" else "#55A868" for s in state_semua]

plt.figure(figsize=(6, 4))
bars = plt.bar(state_semua, nilai_semua, color=warna, width=0.5)
plt.title("Grover's Algorithm (2 Qubit) — Target: '11'")
plt.xlabel("State Qubit")
plt.ylabel("Jumlah Kemunculan (dari 1000 Shots)")
plt.bar_label(bars, padding=3, fontweight="bold")
plt.ylim(0, 1150)
plt.tight_layout()
plt.savefig("hasil_grover.png", dpi=150)
print("[OK] Grafik tersimpan sebagai 'hasil_grover.png'!")
plt.show()