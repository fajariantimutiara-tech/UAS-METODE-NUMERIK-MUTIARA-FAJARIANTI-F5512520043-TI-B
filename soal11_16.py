import numpy as np

# Bagian (a)
A1 = np.array([[1,4,9], [4,9,16], [9,16,25]], dtype=float)
b1 = np.array([14,29,50], dtype=float)
x1 = np.linalg.solve(A1, b1)
invA1 = np.linalg.inv(A1)
kondisi1 = np.linalg.cond(A1, p=np.inf)

# Bagian (b)
A2 = np.array([[1,4,9,16], [4,9,16,25], [9,16,25,36], [16,25,36,49]], dtype=float)
b2 = np.array([30,54,86,126], dtype=float)
x2 = np.linalg.solve(A2, b2)
invA2 = np.linalg.inv(A2)
kondisi2 = np.linalg.cond(A2, p=np.inf)

print("=== Soal 11.16 ===")
print("Bagian (a):")
print(f"x = {np.round(x1,4)}")
print(f"Bilangan kondisi = {kondisi1:.2f}")
print("\nBagian (b):")
print(f"x = {np.round(x2,4)}")
print(f"Bilangan kondisi = {kondisi2:.2f}")