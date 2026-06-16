import numpy as np

def buat_augment(A):
    n = A.shape[0]
    I = np.eye(n)
    return np.hstack((A, I))

A = np.array([[1,2],[3,4]], dtype=float)
aug = buat_augment(A)

print("=== Soal 11.21 ===")
print("Matriks Augmentasi [A | I]:")
print(aug)