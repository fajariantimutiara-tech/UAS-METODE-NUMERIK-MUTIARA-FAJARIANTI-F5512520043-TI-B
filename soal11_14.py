import numpy as np

def gauss_seidel_uji(A, b, max_iter=10):
    n = len(A)
    x = np.zeros(n)
    hasil = []
    for k in range(max_iter):
        for i in range(n):
            sigma = sum(A[i,j]*x[j] for j in range(n) if j != i)
            x[i] = (b[i] - sigma)/A[i,i]
        hasil.append(x.copy())
    return np.array(hasil)

# Sistem dengan kemiringan sama
A = np.array([[1,-1], [1,-1]], dtype=float)
b = np.array([2, 2], dtype=float)

iterasi = gauss_seidel_uji(A, b)
print("=== Soal 11.14 ===")
print("Hasil iterasi:")
for i, val in enumerate(iterasi, 1):
    print(f"Iterasi {i}: {np.round(val,4)}")
print("\n❌ Tidak konvergen: garis sejajar, tidak ada solusi unik")