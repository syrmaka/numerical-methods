# №1

# import numpy as np

# def left(y, h):
#     return h * sum(y[:-1])
# def right(y, h):
#     return h * sum(y[1:])
# def mid(y, h):
#     return h * sum((y[:-1] + y[1:]) / 2)
# def trap(y, h):
#     return h * (y[0] / 2 + sum(y[1:-1]) + y[-1] / 2)


# cases = {
#     'x':   (lambda x: x,        2.0),
#     'x^2': (lambda x: x**2,     8 / 3),
#     'e^x': (lambda x: np.exp(x), np.exp(2) - 1),
# }

# for h in [0.1, 0.05]:
#     x = np.arange(0, 2.0001, h)

#     print(f"\nh = {h}")
#     print("функция\tлевые\tправые\tсредние\tтрапеции")
#     print("-" * 30)

#     for name in cases:
#         f, I = cases[name]
#         y = f(x)

#         print(f"{name}\t{abs(left(y, h) - I):.6f}\t{abs(right(y, h) - I):.6f}\t{abs(mid(y, h) - I):.6f}\t{abs(trap(y, h) - I):.6f}")

# print(f"""
# ВЫВОД
# Левые и правые прямоугольники дают ошибку O(h), а средние и трапеции — O(h^2)
# Видно, что при h = 0.1 -> 0.05 ошибка первых методов падает примерно в 2 раза,
# а вторых — примерно в 4 раза
# Для x интеграл считается точно любым методом, потому что функция линейная
# """)




# №2

# import numpy as np
# import matplotlib.pyplot as plt

# def trap(y, h): return h * (y[0]/2 + sum(y[1:-1]) + y[-1]/2)

# h = 0.5
# t = np.arange(0.0, 10.0 + h/2, h)
# n = len(t)
# v = 3 + 2*np.sin(np.pi * t / 5)
# S_true = 30 + 40/np.pi
# print("истинный путь:", round(S_true, 4), "n =", n)

# np.random.seed(7)
# v02 = v + np.random.normal(0, 0.2, n)
# v10 = v + np.random.normal(0, 1.0, n)

# print("без шума :", round(trap(v, h), 4), " ошибка", round(abs(trap(v, h) - S_true), 4))
# print("σ = 0.2  :", round(trap(v02, h), 4), " ошибка", round(abs(trap(v02, h) - S_true), 4))
# print("σ = 1.0  :", round(trap(v10, h), 4), " ошибка", round(abs(trap(v10, h) - S_true), 4))

# print("теор. ошибка σ=0.2:", round(0.2*np.sqrt(n)*h, 4))
# print("теор. ошибка σ=1.0:", round(1.0*np.sqrt(n)*h, 4))

# k = np.ones(3) / 3
# v_s = np.convolve(v02, k, mode='same')
# print("сглажено :", round(trap(v_s, h), 4), " ошибка", round(abs(trap(v_s, h) - S_true), 4))

# plt.figure(figsize=(10, 5))
# plt.plot(t, v, 'k-', label='истина')
# plt.plot(t, v02, 'r--', label='шум 0.2')
# plt.plot(t, v_s, 'b-', label='сглажено')
# plt.xlabel('t')
# plt.ylabel('v')
# plt.legend()
# plt.grid(True)
# plt.show()




# №3

# import numpy as np
# import matplotlib.pyplot as plt

# def left(y, h):   return h * sum(y[:-1])
# def right(y, h):  return h * sum(y[1:])
# def trap(y, h):   return h * (y[0]/2 + sum(y[1:-1]) + y[-1]/2)

# t = np.arange(0, 26, 2)
# P = np.array([2.0, 1.8, 1.6, 1.7, 2.4, 3.5, 4.6,
#               4.9, 4.4, 3.8, 3.1, 2.5, 2.1])
# h = 2

# EL = left(P, h)
# ER = right(P, h)
# ET = trap(P, h)

# print("левые   :", round(EL, 2))
# print("правые  :", round(ER, 2))
# print("трапеции:", round(ET, 2))
# print("интервал: [", round(min(EL, ER), 2), ";", round(max(EL, ER), 2), "]")

# dP = np.diff(P) / h
# print("макс рост  :", t[np.argmax(dP)], "-", t[np.argmax(dP)+2], "ч,", round(dP.max(), 2), "кВт/ч")
# print("макс падение:", t[np.argmin(dP)], "-", t[np.argmin(dP)+2], "ч,", round(dP.min(), 2), "кВт/ч")
# print("максимум P :", t[np.argmax(P)], "ч,", P.max(), "кВт")

# plt.figure(figsize=(10, 5))
# plt.plot(t, P, 'ko-', label='P(t)')
# plt.fill_between(t, 0, P, color='g', alpha=0.3)
# plt.xlabel('час')
# plt.ylabel('P, кВт')
# plt.title(f'E = {ET:.1f} кВт·ч')
# plt.grid(True)
# plt.legend()
# plt.show()