import numpy as np

def thomas(a, b, c, d):
    n = len(d)
    c_new = np.zeros(n-1)
    d_new = np.zeros(n)
    c_new[0] = c[0]/b[0]
    d_new[0] = d[0]/b[0]
    for i in range(1, n):
        faktor = b[i] - a[i-1]*c_new[i-1]
        if i < n-1:
            c_new[i] = c[i]/faktor
        d_new[i] = (d[i] - a[i-1]*d_new[i-1])/faktor
    x = np.zeros(n)
    x[-1] = d_new[-1]
    for i in range(n-2, -1, -1):
        x[i] = d_new[i] - c_new[i]*x[i+1]
    return x

a = np.array([-0.020875, -0.020875, -0.020875])
b = np.array([2.01475, 2.01475, 2.01475, 2.01475])
c = np.array([-0.020875, -0.020875, -0.020875])
d = np.array([4.175, 0, 0, 2.0875])

T = thomas(a, b, c, d)
print("=== Soal 11.3 ===")
print(f"T1 = {T[0]:.6f}, T2 = {T[1]:.6f}, T3 = {T[2]:.6f}, T4 = {T[3]:.6f}")