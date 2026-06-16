import numpy as np

def matriks_hilbert(n):
    return np.array([[1/(i+j+1) for j in range(n)] for i in range(n)], dtype=float)

A = matriks_hilbert(10)
b = np.sum(A, axis=1)
x_tepat = np.ones(10)
x_hitung = np.linalg.solve(A, b)
kondisi = np.linalg.cond(A)

print("=== Soal 11.19 ===")
print(f"Bilangan kondisi = {kondisi:.2e}")
print(f"Kesalahan rata-rata = {np.mean(np.abs(x_hitung - x_tepat)):.4e}")
print("⚠️ Matriks Hilbert sangat tidak stabil")