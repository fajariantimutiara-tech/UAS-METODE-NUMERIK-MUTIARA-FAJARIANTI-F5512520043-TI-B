import numpy as np

def cholesky_manual(A):
    n = A.shape[0]
    L = np.zeros_like(A)
    for i in range(n):
        for j in range(i+1):
            jumlah = np.sum(L[i,:j]**2)
            if i == j:
                L[i,j] = np.sqrt(A[i,i] - jumlah)
            else:
                L[i,j] = (A[i,j] - np.sum(L[i,:j]*L[j,:j])) / L[j,j]
    return L

A = np.array([
    [8, 20, 15],
    [20, 50, 50],
    [15, 50, 60]
], dtype=float)

L = cholesky_manual(A)
print("=== Soal 11.6 ===")
print("Matriks L:")
print(np.round(L, 4))