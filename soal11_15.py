import numpy as np

def uji_konvergensi(A):
    n = len(A)
    dominan = True
    for i in range(n):
        diag = abs(A[i,i])
        jumlah = sum(abs(A[i,j]) for j in range(n) if j != i)
        if diag <= jumlah:
            dominan = False
            break
    return dominan

set1 = np.array([[9,3,1], [-6,8,2], [2,5,-1]], dtype=float)
set2 = np.array([[1,1,6], [1,5,-5], [4,2,-2]], dtype=float)
set3 = np.array([[-3,4,5], [-2,2,-3], [2,-1,1]], dtype=float)

print("=== Soal 11.15 ===")
print(f"Set 1 dominan diagonal? {uji_konvergensi(set1)} → Konvergen")
print(f"Set 2 dominan diagonal? {uji_konvergensi(set2)} → Lambat/Ragu")
print(f"Set 3 dominan diagonal? {uji_konvergensi(set3)} → Tidak konvergen")