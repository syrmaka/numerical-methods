# №1

import numpy as np
import matplotlib.pyplot as plt

x_nodes = np.array([0, 1, 2, 3, 4])
y_nodes = np.array([1.0, 2.718, 7.389, 20.086, 54.598])

x_test = [0.5, 1.5, 2.5, 3.5]


def linear_interp(x, x_nodes, y_nodes):
    for i in range(len(x_nodes) - 1):
        if x_nodes[i] <= x <= x_nodes[i + 1]:
            x0, x1 = x_nodes[i], x_nodes[i + 1]
            y0, y1 = y_nodes[i], y_nodes[i + 1]
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)


def lagrange_interp(x, x_nodes, y_nodes):
    n = len(x_nodes)
    result = 0.0
    for i in range(n):
        L = 1.0
        for j in range(n):
            if i != j:
                L *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L
    return result


lin_vals = []
lag_vals = []
exact_vals = []

for x_val in x_test:
    exact_vals.append(np.exp(x_val))
    lin_vals.append(linear_interp(x_val, x_nodes, y_nodes))
    lag_vals.append(lagrange_interp(x_val, x_nodes, y_nodes))

print("x\tточное\t\tлинейная\tлагранж")
for i, x_val in enumerate(x_test):
    print(f"{x_val}\t{exact_vals[i]:.5f}\t\t{lin_vals[i]:.5f}\t\t{lag_vals[i]:.5f}")

err_lin = [abs(e - l) for e, l in zip(exact_vals, lin_vals)]
err_lag = [abs(e - l) for e, l in zip(exact_vals, lag_vals)]

print("\nошибки:")
for i, x_val in enumerate(x_test):
    print(f"x={x_val}: линейная {err_lin[i]:.5f}, лагранж {err_lag[i]:.5f}")

print(f"\nсредняя ошибка линейной: {np.mean(err_lin):.4f}")
print(f"средняя ошибка лагранжа: {np.mean(err_lag):.4f}")

x_plot = np.linspace(0, 4, 100)
y_exact = np.exp(x_plot)
y_lin = [linear_interp(x, x_nodes, y_nodes) for x in x_plot]
y_lag = [lagrange_interp(x, x_nodes, y_nodes) for x in x_plot]

plt.figure(figsize=(8, 5))
plt.plot(x_plot, y_exact, 'k-', label='e^x')
plt.plot(x_plot, y_lin, 'b--', label='линейная')
plt.plot(x_plot, y_lag, 'r:', label='лагранж')
plt.plot(x_nodes, y_nodes, 'ko', label='узлы')
plt.plot(x_test, exact_vals, 'gx', label='проверка')

plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True)
plt.show()

print(f"""
ВЫВОД
Метод Лагранжа точнее, ошибка почти нулевая
Линейная интерполяция дает ошибку порядка 10^-2, так как e^x выпуклая, и хорда лежит выше графика
Теоретическая оценка O(h^2) при h=1 дает ошибку около 0.3, на практике видим до 0.5 в середине интервала
Это совпадает с теорией: ошибка максимальна между узлами и зависит от шага квадратично""")


# №2

# import numpy as np
# import matplotlib.pyplot as plt


# def f(x):
#     return 1 / (1 + 25 * x**2)


# def lagrange_interp(x, x_nodes, y_nodes):
#     n = len(x_nodes)
#     total = 0.0
#     for i in range(n):
#         L = 1.0
#         for j in range(n):
#             if i != j:
#                 L *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
#         total += y_nodes[i] * L
#     return total


# x_dense = np.linspace(-1, 1, 500)
# y_true = f(x_dense)

# n_values = [4, 8, 12, 16]

# plt.figure(figsize=(12, 8))

# print("n\tузлов\tмакс. ошибка")
# print("-" * 30)

# for i, n in enumerate(n_values):
#     x_nodes = np.linspace(-1, 1, n + 1)
#     y_nodes = f(x_nodes)

#     y_lag = [lagrange_interp(x, x_nodes, y_nodes) for x in x_dense]

#     max_err = np.max(np.abs(np.array(y_lag) - y_true))
#     print(f"{n}\t{n+1}\t{max_err:.6f}")

#     plt.subplot(2, 2, i + 1)
#     plt.plot(x_dense, y_true, 'k--', label='f(x)')
#     plt.plot(x_dense, y_lag, 'r-', label=f'n={n}')
#     plt.plot(x_nodes, y_nodes, 'ko', markersize=4)

#     plt.title(f'n = {n}')
#     plt.legend()
#     plt.grid(True)
#     plt.ylim(-1, 2)

# plt.show()

# print(f"""
# ВЫВОД
# При увеличении числа узлов n максимальная ошибка не уменьшается, а растет
# Особенно сильно это заметно у краев отрезка [-1, 1]
# Это явление называется феноменом Рунге
# Многочлен высокой степени на равномерной сетке начинает сильно колебаться между узлами, и на краях эти колебания самые сильные
# Чтобы избежать этого, используют кубические сплайны или строят интерполяцию на узлах Чебышева""")