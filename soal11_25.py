import numpy as np

def cholesky(A):
    n = A.shape[0]
    L = np.zeros_like(A)
    for i in range(n):
        for j in range(i+1):
            jumlah = sum(L[i,k]*L[j,k] for k in range(j))
            if i == j:
                L[i,j] = np.sqrt(A[i,i] - jumlah)
            else:
                L[i,j] = (A[i,j] - jumlah)/L[j,j]
    return L

A = np.array([[6,15,55],[15,55,225],[55,225,979]], dtype=float)
L = cholesky(A)

print("=== Soal 11.25 ===")
print("Matriks L:")
print(np.round(L,4))
print("\nValidasi L x Lᵀ = A:")
print(np.round(L @ L.T,4))