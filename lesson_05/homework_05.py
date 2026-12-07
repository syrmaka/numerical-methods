# f(x) = x^3 - 2x - 5

# def f(x):
#     return x**3 - 2*x - 5


# def bisection(f, a, b, eps, max_iter=100):
#     log = []
#     for k in range(1, max_iter + 1):
#         c = (a + b) / 2
#         fc = f(c)
#         log.append((k, a, b, c, fc, b - a))
#         if b - a < eps or abs(fc) < eps:
#             return c, log
#         if f(a) * fc < 0:
#             b = c
#         else:
#             a = c
#     return (a + b) / 2, log


# # проверка знака
# print("f(2) =", f(2))
# print("f(3) =", f(3))
# print()

# eps = 1e-6
# root, journal = bisection(f, 2, 3, eps)

# print("| k | a | b | c | f(c) | b-a |")
# for row in journal:
#     print(f"| {row[0]} | {row[1]:.6f} | {row[2]:.6f} | {row[3]:.6f} | {row[4]:.6f} | {row[5]:.2e} |")

# print()
# print("корень:", root)
# print("f(root) =", f(root))
# print("|f(root)| < 1e-6 ?", abs(f(root)) < eps)

# print()
# print("итераций:", len(journal))
# print("log2(1/eps) =", 19.93)






import matplotlib.pyplot as plt
import numpy as np

def f(x):
    return x**3 - 4*x


def bisection(f, a, b, eps, max_iter=200):
    it = 0
    while b - a >= eps and it < max_iter:
        c = (a + b) / 2
        if abs(f(c)) < eps:
            return c, it
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
        it += 1
    return (a + b) / 2, it


x = np.linspace(-3, 3, 601)
plt.plot(x, f(x))
plt.axhline(0, color="black", linewidth=0.5)
plt.grid()
plt.title("f(x) = x^3 - 4x")
plt.show()

# значения в целых точках
print("x : f(x)")
for xi in [-3, -2, -1, 0, 1, 2, 3]:
    print(xi, ":", f(xi))

# корни на [-3,-1], [-1,1], [1,3]
eps = 1e-8
intervals = [(-3, -1), (-1, 1), (1, 3)]
analytical = [-2, 0, 2]

print()
print("| интервал | корень | аналит. | |Δ| | итераций |")
for i in range(3):
    a, b = intervals[i]
    r, it = bisection(f, a, b, eps)
    print(f"| [{a}, {b}] | {r:.8f} | {analytical[i]} | {abs(r - analytical[i]):.2e} | {it} |")

# x(x-2)(x+2) = 0
print()
print("итераций почти одинаково, длины интервалов равны")
print("на [-3,3] целиком найдётся только x=0, остальные потеряются")






# import math
# import matplotlib.pyplot as plt

# def f(x):
#     return math.exp(x) - 3*x


# def bisection(f, a, b, eps, max_iter=200):
#     it = 0
#     while b - a >= eps and it < max_iter:
#         c = (a + b) / 2
#         if abs(f(c)) < eps:
#             return c, it
#         if f(a) * f(c) < 0:
#             b = c
#         else:
#             a = c
#         it += 1
#     return (a + b) / 2, it


# print("f(0) =", f(0))
# print("f(1) =", f(1))
# print()

# eps_list = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]
# rows = []

# for eps in eps_list:
#     root, it = bisection(f, 0, 1, eps)
#     rows.append((eps, it, abs(f(root))))
#     print(f"eps={eps:.0e}  итераций={it}  |f|={abs(f(root)):.2e}")

# print()
# print("| eps | итераций | |f(root)| |")
# for eps, it, fr in rows:
#     print(f"| {eps:.0e} | {it} | {fr:.2e} |")

# iters = [r[1] for r in rows]
# plt.semilogx(eps_list, iters, "o-")
# plt.xlabel("eps")
# plt.ylabel("итераций")
# plt.grid()
# plt.title("итерации от точности")
# plt.show()

# print()
# for eps in eps_list:
#     print(f"eps={eps:.0e}: log2 = {math.log2(1/eps):.2f}")

# print()
# print("точность +2 порядка -> +6-7 итераций")
# print("медленно, потому что интервал делится всего на 2")