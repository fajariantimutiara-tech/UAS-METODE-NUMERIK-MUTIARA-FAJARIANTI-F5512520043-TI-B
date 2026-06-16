import numpy as np

A = np.array([[4,3,2], [1,1,1], [2,1,3]], dtype=float)
b = np.array([960, 510, 610], dtype=float)

x = np.linalg.solve(A, b)

print("=== Soal 11.18 ===")
print(f"Transistor = {x[0]:.0f}")
print(f"Resistor = {x[1]:.0f}")
print(f"Komputer Chip = {x[2]:.0f}")