import numpy as np

# Sistem persamaan tridiagonal
A = np.array([
    [0.8, -0.4, 0.0],
    [-0.4, 0.8, -0.4],
    [0.0, -0.4, 0.8]
], dtype=float)
b = np.array([41, 25, 105], dtype=float)

# Penyelesaian
x = np.linalg.solve(A, b)

print("=== Soal 11.1 ===")
print(f"x1 = {x[0]:.4f}")
print(f"x2 = {x[1]:.4f}")
print(f"x3 = {x[2]:.4f}")