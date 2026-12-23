# Билет №8

import numpy as np

# 1
A = np.array([[1,2],
              [3,4]])
b = np.array([5,11])

x = np.linalg.solve(A,b)
detA = np.linalg.det(A)
Ainv = np.linalg.inv(A)
condA = np.linalg.cond(A)

print("x =", x)
print("det A = ", detA)
print("A^-1 =\n", Ainv)
print("cond(A) =", condA)

# 2
b_eps = np.array([5.01, 11])
x_eps = np.linalg.solve(A, b_eps)

print("x-eps =", x_eps)
print("разница =", x_eps - x)

rel_b = np.linalg.norm(b_eps - b) / np.linalg.norm(b)
rel_x = np.linalg.norm(x_eps - x) / np.linalg.norm(x)

print("относительное изменение b =", rel_b)
print("относитепльное изменение x =", rel_x)

r = b_eps - A @ x_eps
print("невязка =", r)

# 3
import matplotlib.pyplot as plt

x_vals = np.array([-3, -2, -1, 0, 1, 2, 3])
y_vals = x_vals ** 2

plt.plot(x_vals, y_vals, marker='o')
plt.xlabel("x")
plt.ylabel("y")
plt.title("y = x^2")
plt.grid()
plt.show()


print("Вывод: cond(A) около 15, значит решение умеренно устойчиво - ошибка в b усиливается примерно в 13-15 раз.")
