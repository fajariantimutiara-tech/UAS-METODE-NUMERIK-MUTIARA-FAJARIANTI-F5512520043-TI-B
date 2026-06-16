import numpy as np
from scipy.linalg import lu

# Matriks contoh 11.1
A = np.array([
    [3, -0.1, -0.2],
    [0.1, 7, -0.3],
    [0.3, -0.2, 10]
], dtype=float)

# Dekomposisi LU
P, L, U = lu(A)

# Cari invers
n = A.shape[0]
invA = np.zeros_like(A)
I = np.eye(n)

for i in range(n):
    y = np.linalg.solve(L, I[:,i])
    invA[:,i] = np.linalg.solve(U, y)

print("=== Soal 11.2 ===")
print("Matriks Invers A:")
print(np.round(invA, 6))