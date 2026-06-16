import numpy as np

def gauss_seidel_relaksasi(A, b, tol=5, max_iter=100, lam=1.0):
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
            return x, k+1, err
    return x, max_iter, err

A = np.array([[0.8,-0.4,0], [-0.4,0.8,-0.4], [0,-0.4,0.8]], dtype=float)
b = np.array([41,25,105], dtype=float)

hasil, iter, err = gauss_seidel_relaksasi(A, b, lam=1.2)
print("=== Soal 11.8 ===")
print(f"Hasil: {np.round(hasil,4)}")
print(f"Iterasi: {iter}, Kesalahan: {err:.4f}%")