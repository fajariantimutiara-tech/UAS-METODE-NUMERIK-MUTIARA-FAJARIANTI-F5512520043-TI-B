import numpy as np

A = np.array([
    [6, 15, 55],
    [15, 55, 225],
    [55, 225, 979]
], dtype=float)
b = np.array([152.6, 585.6, 2488.8], dtype=float)

L = np.linalg.cholesky(A)
y = np.linalg.solve(L, b)
x = np.linalg.solve(L.T, y)

print("=== Soal 11.5 ===")
print("Matriks L:")
print(np.round(L, 4))
print(f"\nHasil: a0 = {x[0]:.4f}, a1 = {x[1]:.4f}, a2 = {x[2]:.4f}")