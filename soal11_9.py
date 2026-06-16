import numpy as np

def gauss_seidel(A, b, tol=5, max_iter=100):
    n = len(A)
    x = np.zeros(n)
    for k in range(max_iter):
        x_lama = x.copy()
        for i in range(n):
            sigma = sum(A[i,j]*x[j] for j in range(n) if j != i)
            x[i] = (b[i] - sigma)/A[i,i]
        err = np.linalg.norm((x - x_lama)/np.maximum(np.abs(x), 1e-10), ord=np.inf)*100
        if err < tol:
            return x, k+1
    return x, max_iter

A = np.array([[15,-3,-1], [-3,18,-6], [-4,-1,12]], dtype=float)
b = np.array([3300, 1200, 2400], dtype=float)

c, iter = gauss_seidel(A, b)
print("=== Soal 11.9 ===")
print(f"c1 = {c[0]:.2f}, c2 = {c[1]:.2f}, c3 = {c[2]:.2f}")
print(f"Iterasi: {iter}")