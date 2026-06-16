import numpy as np
import matplotlib.pyplot as plt

# Parameter
D = 2.0
U = 1.0
k = 0.2
L = 10
n = 10
dx = L/n

# Bangun sistem
A = np.zeros((n+1, n+1))
b = np.zeros(n+1)
A[0,0] = 1; b[0] = 80
A[n,n] = 1; b[n] = 20

for i in range(1, n):
    A[i,i-1] = D/dx**2 + U/(2*dx)
    A[i,i] = -2*D/dx**2 - k
    A[i,i+1] = D/dx**2 - U/(2*dx)

c = np.linalg.solve(A, b)
x = np.linspace(0, L, n+1)

plt.plot(x, c, 'b-o')
plt.xlabel('Jarak x')
plt.ylabel('Konsentrasi c')
plt.grid(True)
plt.title('Profil Konsentrasi')
plt.savefig('konsentrasi.png')
plt.close()

print("=== Soal 11.27 ===")
print("Profil konsentrasi tersimpan sebagai 'konsentrasi.png'")
print(f"Konsentrasi: {np.round(c,2)}")