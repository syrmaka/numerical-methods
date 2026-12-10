# №1

# import numpy as np
# import matplotlib.pyplot as plt

# x_nodes = np.array([0, 1, 2, 3, 4])
# y_nodes = np.array([1.0, 2.718, 7.389, 20.086, 54.598])

# x_test = [0.5, 1.5, 2.5, 3.5]


# def linear_interp(x, x_nodes, y_nodes):
#     for i in range(len(x_nodes) - 1):
#         if x_nodes[i] <= x <= x_nodes[i + 1]:
#             x0, x1 = x_nodes[i], x_nodes[i + 1]
#             y0, y1 = y_nodes[i], y_nodes[i + 1]
#             return y0 + (y1 - y0) * (x - x0) / (x1 - x0)


# def lagrange_interp(x, x_nodes, y_nodes):
#     n = len(x_nodes)
#     result = 0.0
#     for i in range(n):
#         L = 1.0
#         for j in range(n):
#             if i != j:
#                 L *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
#         result += y_nodes[i] * L
#     return result


# lin_vals = []
# lag_vals = []
# exact_vals = []

# for x_val in x_test:
#     exact_vals.append(np.exp(x_val))
#     lin_vals.append(linear_interp(x_val, x_nodes, y_nodes))
#     lag_vals.append(lagrange_interp(x_val, x_nodes, y_nodes))

# print("x\tточное\t\tлинейная\tлагранж")
# for i, x_val in enumerate(x_test):
#     print(f"{x_val}\t{exact_vals[i]:.5f}\t\t{lin_vals[i]:.5f}\t\t{lag_vals[i]:.5f}")

# err_lin = [abs(e - l) for e, l in zip(exact_vals, lin_vals)]
# err_lag = [abs(e - l) for e, l in zip(exact_vals, lag_vals)]

# print("\nошибки:")
# for i, x_val in enumerate(x_test):
#     print(f"x={x_val}: линейная {err_lin[i]:.5f}, лагранж {err_lag[i]:.5f}")

# print(f"\nсредняя ошибка линейной: {np.mean(err_lin):.4f}")
# print(f"средняя ошибка лагранжа: {np.mean(err_lag):.4f}")

# x_plot = np.linspace(0, 4, 100)
# y_exact = np.exp(x_plot)
# y_lin = [linear_interp(x, x_nodes, y_nodes) for x in x_plot]
# y_lag = [lagrange_interp(x, x_nodes, y_nodes) for x in x_plot]

# plt.figure(figsize=(8, 5))
# plt.plot(x_plot, y_exact, 'k-', label='e^x')
# plt.plot(x_plot, y_lin, 'b--', label='линейная')
# plt.plot(x_plot, y_lag, 'r:', label='лагранж')
# plt.plot(x_nodes, y_nodes, 'ko', label='узлы')
# plt.plot(x_test, exact_vals, 'gx', label='проверка')

# plt.xlabel('x')
# plt.ylabel('y')
# plt.legend()
# plt.grid(True)
# plt.show()

# print(f"""
# ВЫВОД
# Метод Лагранжа точнее, ошибка почти нулевая
# Линейная интерполяция дает ошибку порядка 10^-2, так как e^x выпуклая, и хорда лежит выше графика
# Теоретическая оценка O(h^2) при h=1 дает ошибку около 0.3, на практике видим до 0.5 в середине интервала
# Это совпадает с теорией: ошибка максимальна между узлами и зависит от шага квадратично""")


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



# №3

# import numpy as np
# import matplotlib.pyplot as plt

# rng = np.random.default_rng(0)
# n = 30
# x = rng.uniform(0, 10, n)
# y_true = 3 * x + 2
# y = y_true + rng.normal(0, 1.5, n)

# y_out = y.copy()
# y_out[14] += 20

# def msk_linear(x, y):
#     sum_x = np.sum(x)
#     sum_y = np.sum(y)
#     sum_xx = np.sum(x * x)
#     sum_xy = np.sum(x * y)
#     a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x ** 2)
#     b = (sum_y - a * sum_x) / n
#     return a, b

# def metrics(x, y, a, b):
#     pred = a * x + b
#     res = y - pred
#     ss_res = np.sum(res ** 2)
#     ss_tot = np.sum((y - np.mean(y)) ** 2)
#     r2 = 1 - ss_res / ss_tot
#     rmse = np.sqrt(ss_res / len(x))
#     return res, r2, rmse

# a_out, b_out = msk_linear(x, y_out)
# a_in, b_in = msk_linear(x, y)

# res_out, r2_out, rmse_out = metrics(x, y_out, a_out, b_out)
# res_in, r2_in, rmse_in = metrics(x, y, a_in, b_in)

# print("с выбросом:")
# print(f"a = {a_out:.4f}, b = {b_out:.4f}, R2 = {r2_out:.4f}, RMSE = {rmse_out:.4f}")
# print("\nбез выброса:")
# print(f"a = {a_in:.4f}, b = {b_in:.4f}, R2 = {r2_in:.4f}, RMSE = {rmse_in:.4f}")

# fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# axes[0].scatter(x, y_out, alpha=0.6, label='данные')
# axes[0].plot(x, a_out * x + b_out, 'r-', label='МНК с выбросом')
# axes[0].plot(x, y_true, 'g--', label='истина')
# axes[0].set_title('С выбросом')
# axes[0].legend()
# axes[0].grid(True, alpha=0.3)

# axes[1].scatter(x, y, alpha=0.6, label='данные')
# axes[1].plot(x, a_in * x + b_in, 'r-', label='МНК без выброса')
# axes[1].plot(x, y_true, 'g--', label='истина')
# axes[1].set_title('Без выброса')
# axes[1].legend()
# axes[1].grid(True, alpha=0.3)
# plt.show()

# fig2, axes2 = plt.subplots(1, 2, figsize=(12, 5))
# axes2[0].scatter(x, res_out, color='crimson')
# axes2[0].axhline(0, color='k', linestyle='--')
# axes2[0].set_title('Остатки (с выбросом)')
# axes2[0].grid(True, alpha=0.3)

# axes2[1].scatter(x, res_in, color='crimson')
# axes2[1].axhline(0, color='k', linestyle='--')
# axes2[1].set_title('Остатки (без выброса)')
# axes2[1].grid(True, alpha=0.3)
# plt.show()

# print(f"""
# ВЫВОД
# Выброс сильно тянет прямую на себя, из-за чего коэффициенты a и b смещаются от истины
# МНК чувствителен к выбросам, потому что ошибка возводится в квадрат, и одна большая точка вносит огромный вклад в сумму
# Чтобы уменьшить влияние выброса, можно использовать робастные методы (например, Huber loss) или просто удалить аномалию""")


# №4

# import numpy as np
# import matplotlib.pyplot as plt

# rng = np.random.default_rng(1)
# n = 40
# x = rng.uniform(-5, 5, n)
# y_true = 0.5 * x**2 + x + 3
# y = y_true + rng.normal(0, 1, n)

# def metrics2(y, pred):
#     res = y - pred
#     ss_res = np.sum(res ** 2)
#     ss_tot = np.sum((y - np.mean(y)) ** 2)
#     r2 = 1 - ss_res / ss_tot
#     rmse = np.sqrt(ss_res / len(y))
#     return res, r2, rmse

# c1 = np.polyfit(x, y, 1)
# p1 = np.polyval(c1, x)
# r1, r2_1, rmse1 = metrics2(y, p1)

# c2 = np.polyfit(x, y, 2)
# p2 = np.polyval(c2, x)
# r2_, r2_2, rmse2 = metrics2(y, p2)

# c3 = np.polyfit(x, y, 3)
# p3 = np.polyval(c3, x)
# r3, r2_3, rmse3 = metrics2(y, p3)

# print("\nмодель\t\tR2\t\tRMSE")
# print(f"линейная\t{r2_1:.4f}\t\t{rmse1:.4f}")
# print(f"квадратичная\t{r2_2:.4f}\t\t{rmse2:.4f}")
# print(f"кубическая\t{r2_3:.4f}\t\t{rmse3:.4f}")
# print(f"\nкоэфф. квадратичной: {c2[0]:.4f}, {c2[1]:.4f}, {c2[2]:.4f}")

# fig, axes = plt.subplots(1, 2, figsize=(12, 5))
# axes[0].scatter(x, r1, color='crimson', alpha=0.7)
# axes[0].axhline(0, color='k', linestyle='--')
# axes[0].set_title('Остатки: линейная')
# axes[0].grid(True, alpha=0.3)

# axes[1].scatter(x, r2_, color='crimson', alpha=0.7)
# axes[1].axhline(0, color='k', linestyle='--')
# axes[1].set_title('Остатки: квадратичная')
# axes[1].grid(True, alpha=0.3)
# plt.show()

# x_plot = np.linspace(-5, 5, 100)
# plt.figure(figsize=(8, 5))
# plt.scatter(x, y, alpha=0.5, label='данные')
# plt.plot(x_plot, np.polyval(c1, x_plot), 'b--', label='линейная')
# plt.plot(x_plot, np.polyval(c2, x_plot), 'r-', label='квадратичная')
# plt.plot(x_plot, 0.5 * x_plot**2 + x_plot + 3, 'g:', label='истина')
# plt.legend()
# plt.grid(True, alpha=0.3)
# plt.show()

# print(f"""
# ВЫВОД
# Адекватная модель здесь квадратичная: она дает высокий R2 и низкий RMSE, остатки без структуры
# У линейной модели на графике остатков видна дуга — значит, она не уловила квадратичный тренд
# Переход к кубической почти ничего не меняет, так как истинная зависимость — парабола, и лишний член подгоняется под шум""")