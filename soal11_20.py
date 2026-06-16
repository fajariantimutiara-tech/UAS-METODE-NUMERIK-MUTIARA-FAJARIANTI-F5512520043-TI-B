import numpy as np

def vandermonde(x):
    n = len(x)
    return np.array([[xi**j for j in range(n)] for xi in x], dtype=float)

x = [4, 2, 7, 10, 3, 5]
A = vandermonde(x)
b = np.sum(A, axis=1)
x_tepat = np.ones(6)
x_hitung = np.linalg.solve(A, b)
kondisi = np.linalg.cond(A)

print("=== Soal 11.20 ===")
print(f"Bilangan kondisi = {kondisi:.2e}")
print(f"Kesalahan rata-rata = {np.mean(np.abs(x_hitung - x_tepat)):.4e}")