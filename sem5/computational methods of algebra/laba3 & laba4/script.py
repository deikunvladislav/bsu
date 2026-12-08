import numpy as np

A = [
    [0.9384,  0.0000, -0.2451,  0.1724,  0.2873],
    [-0.0575, 0.6128,  0.0000, -0.1168,  0.0383],
    [0.0192, -0.1724,  1.1107,  0.0211,  0.0670],
    [0.0575,  0.0000, -0.1398,  1.1107,  0.0000],
    [0.0383, -0.0575,  0.2777, -0.0230,  0.8043]
]
b = [2.9951, -3.3187, 2.6676, 3.3398, -3.9181]
n = 5
eps = 1e-5
alpha = 1.2

# 0. ТОЧНОЕ РЕШЕНИЕ Метод Гаусса
print("\n=== Решение Гауссом ===")
x_exact = np.linalg.solve(A, b)
print("\nВектор решения x:")
for i in range(n):
    print(f"x[{i}] = {x_exact[i]:.6f}")

r_exact = [0.0] * n
for i in range(n):
    s = 0.0
    for j in range(n):
        s += A[i][j] * x_exact[j]
    r_exact[i] = s - b[i]

print("Невязка r = Ax - b:")
for i in range(n):
    print(f"  r[{i}] = {r_exact[i]:.2e}")

r_exact_norm = max(abs(val) for val in r_exact)
print(f"||r||_I = {r_exact_norm:.2e}")

print("Число операций: 2*n^3/3 + 3*n^2/2 - 7*n/6 = 127")


# 1. МЕТОД ПРОСТОЙ ИТЕРАЦИИ 
print("\n=== Метод простой итерации ===")

B = [[0.0] * n for _ in range(n)]
for i in range(n):
    for j in range(n):
        B[i][j] = -A[i][j] / alpha
        if i == j:
            B[i][j] += 1.0

B_norm = 0.0
for i in range(n):
    row_sum = 0.0
    for j in range(n):
        row_sum += abs(B[i][j])
    if row_sum > B_norm:
        B_norm = row_sum
print(f"||B||_I = {B_norm:.5f}")

c = [b[i] / alpha for i in range(n)]

x_si = b.copy()
iters_si = 0
ops_si = 0

while True:
    x_new = [0.0] * n
    for i in range(n):
        s = 0.0
        for j in range(n):
            s += B[i][j] * x_si[j]
            ops_si += 2 
        x_new[i] = s + c[i]
        ops_si += 1 
    
    diff = max(abs(x_new[i] - x_si[i]) for i in range(n))
    x_si = x_new
    iters_si += 1
    if diff < eps:
        break

r_si = [0.0] * n
for i in range(n):
    s = 0.0
    for j in range(n):
        s += A[i][j] * x_si[j]
    r_si[i] = s - b[i]

print("\nВектор решения x:")
for i in range(n):
    print(f"x[{i}] = {x_si[i]:.6f}")

print(f"\nЧисло итераций: {iters_si}")
print(f"Число операций: {ops_si}")

print("Невязка r = Ax - b:")
for i in range(n):
    print(f"  r[{i}] = {r_si[i]:.2e}")

r_si_norm = max(abs(val) for val in r_si)
print(f"||r||_I = {r_si_norm:.2e}")



# 2. МЕТОД ПОКООРДИНАТНОГО СПУСКА
print("\n=== Метод покоординатного спуска ===")

A_np = np.array(A, dtype=float)
b_np = np.array(b, dtype=float)

D = np.diag(np.diag(A_np))
L = np.tril(A_np, -1)
U = np.triu(A_np, 1)

B_GS = -np.linalg.solve(D + L, U)
B_GS_norm = np.linalg.norm(B_GS, ord=np.inf)

print(f"||B_GS||_inf = {B_GS_norm:.5f}")

x_cd = np.array(b, dtype=float)

iters_cd = 0
ops_cd = 0
max_iter = 100000

while True:
    x_old = x_cd.copy()

    for i in range(n):

        s = 0.0

        for j in range(n):
            if j < i:
                s += A_np[i, j] * x_cd[j]
            elif j > i:
                s += A_np[i, j] * x_old[j]

            ops_cd += 2

        x_cd[i] = (b_np[i] - s) / A_np[i, i]

        ops_cd += 2

    diff = np.linalg.norm(x_cd - x_old, ord=np.inf)

    iters_cd += 1

    if diff < eps:
        break

    if iters_cd >= max_iter:
        print("Достигнуто максимальное количество итераций.")
        break

r_cd = A_np @ x_cd - b_np
r_cd_norm = np.linalg.norm(r_cd, ord=np.inf)

print("\nВектор решения x:")
for i in range(n):
    print(f"x[{i}] = {x_cd[i]:.6f}")

print(f"\nЧисло итераций (полных циклов): {iters_cd}")
print(f"Число операций: {ops_cd}")

print("Невязка r = Ax - b:")
for i in range(n):
    print(f"  r[{i}] = {r_cd[i]:.2e}")

print(f"||r||_inf = {r_cd_norm:.2e}")