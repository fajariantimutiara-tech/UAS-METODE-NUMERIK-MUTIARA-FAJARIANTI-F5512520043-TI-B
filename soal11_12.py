import numpy as np

def gauss_seidel_relaksasi(A, b, lam=1.0, tol=5, max_iter=100):
    n = len(A)
    x = np.zeros(n)
    for k in range(max_iter):
        x_lama = x.copy()
        for i in range(n):
            sigma = sum(A[i,j]*x[j] for j in range(n) if j != i)
            x_baru = (b[i] - sigma)/A[i,i]
            x[i] = (1-lam)*x[i] + lam*x_baru
        err = np.linalg.norm((x - x_lama)/np.maximum(np.abs(x), 1e-10), ord=np.inf)*100
        if err < tol:
            return x, k+1
    return x, max_iter

# Susun ulang agar dominan diagonal
A = np.array([[12,1,-3], [-1,6,-1], [1,9,6]], dtype=float)
b = np.array([50, 3, 40], dtype=float)

x1, it1 = gauss_seidel_relaksasi(A, b, lam=1.0)
x2, it2 = gauss_seidel_relaksasi(A, b, lam=0.95)

print("=== Soal 11.12 ===")
print(f"Tanpa relaksasi: x = {np.round(x1,4)}, iter = {it1}")
print(f"Dengan λ=0.95: x = {np.round(x2,4)}, iter = {it2}")