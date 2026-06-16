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

A = np.array([[10,2,-1], [-3,-6,2], [1,1,5]], dtype=float)
b = np.array([27, -61.5, -21.5], dtype=float)

x, iter = gauss_seidel(A, b)
print("=== Soal 11.11 ===")
print(f"x1 = {x[0]:.2f}, x2 = {x[1]:.2f}, x3 = {x[2]:.2f}")
print(f"Iterasi: {iter}")