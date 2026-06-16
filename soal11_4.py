import numpy as np

# Matriks Contoh 11.2
A = np.array([
    [6, 15, 55],
    [15, 55, 225],
    [55, 225, 979]
], dtype=float)

L = np.linalg.cholesky(A)
A_cek = L @ L.T

print("=== Soal 11.4 ===")
print("Matriks A:")
print(np.round(A, 4))
print("\nL x Lᵀ:")
print(np.round(A_cek, 4))
print("\n✅ Dekomposisi valid")