import numpy as np
import matplotlib.pyplot as plt

def operasi_gauss(n): return n**3/3 + n**2 - n/3
def operasi_thomas(n): return 3*n - 2

n_range = np.arange(2, 21)
gauss = [operasi_gauss(n) for n in n_range]
thomas = [operasi_thomas(n) for n in n_range]

plt.figure(figsize=(8,5))
plt.plot(n_range, gauss, label='Eliminasi Gauss', marker='o')
plt.plot(n_range, thomas, label='Algoritma Thomas', marker='s')
plt.xlabel('Ukuran n')
plt.ylabel('Jumlah operasi')
plt.legend()
plt.grid(True)
plt.title('Perbandingan Jumlah Operasi')
plt.savefig('perbandingan_operasi.png')
plt.close()

print("=== Soal 11.23 ===")
print("Grafik tersimpan sebagai 'perbandingan_operasi.png'")
print("✅ Algoritma Thomas jauh lebih efisien")