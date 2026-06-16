import numpy as np

A = np.array([
    [9, 0, 0],
    [0, 25, 0],
    [0, 0, 4]
], dtype=float)

L = np.linalg.cholesky(A)

print("=== Soal 11.7 ===")
print("Matriks L:")
print(L)
print("\n✅ Sesuai akar kuadrat elemen diagonal")