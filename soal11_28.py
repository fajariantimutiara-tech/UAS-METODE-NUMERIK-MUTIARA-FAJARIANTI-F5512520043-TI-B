import numpy as np

def eliminasi_pita5(A, b):
    n = len(b)
    Ab = np.hstack((A, b.reshape(-1,1)))
    for i in range(n):
        Ab[i,:] /= Ab[i,i]
        for j in range(max(0,i-2), min(n,i+3)):
            if j != i:
                Ab[j,:] -= Ab[j,i] * Ab[i,:]
    return Ab[:,-1]

A = np.array([
    [8, -2, -1, 0, 0],
    [-2, 9, -4, -1, 0],
    [-1, -3, 7, -1, -2],
    [0, -4, 2, 12, -5],
    [0, 0, -7, -3, 15]
], dtype=float)
b = np.array([5, 2, 1, 1, 5], dtype=float)

x = eliminasi_pita5(A, b)
print("=== Soal 11.28 ===")
print(f"Hasil x = {np.round(x,4)}")