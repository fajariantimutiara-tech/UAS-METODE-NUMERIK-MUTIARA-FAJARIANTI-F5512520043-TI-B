import numpy as np

# Persamaan dalam bentuk Ax = b
A = np.array([[0,7,-5], [0,4,7], [-4,-7,3]], dtype=float)
b = np.array([-50, -30, 0], dtype=float)

x = np.linalg.solve(A, b)
invA = np.linalg.inv(A)
transA = A.T

print("=== Soal 11.22 ===")
print("A ="); print(A)
print("b ="); print(b)
print(f"\nx = {np.round(x,4)}")
print("Transpose A:"); print(transA)
print("Invers A:"); print(np.round(invA,4))