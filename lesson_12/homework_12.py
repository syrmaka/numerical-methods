import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import lagrange as sp_lagrange

def linear_interp(x, y, xx):
    return np.interp(xx, x, y)

def lagrange(x, y, xx):
    n = len(x)
    res = np.zeros(len(xx))
    for i in range(n):
        p = np.ones(len(xx))
        for j in range(n):
            if i != j:
                p = p * (xx - x[j]) / (x[i] - x[j])
        res = res + y[i] * p
    return res

def f(x):
    return 1.0 / (1.0 + 25.0 * x**2)

x = np.array([-1.0, -0.8, -0.6, -0.4, -0.2, 0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
y = f(x)

xx = np.linspace(-1, 1, 200)
yy = f(xx)

ylin = linear_interp(x, y, xx)
ylag = lagrange(x, y, xx)
p = sp_lagrange(x, y)
ylag_sp = p(xx)

e1 = np.abs(yy - ylin)
e2 = np.abs(yy - ylag)
e3 = np.abs(yy - ylag_sp)

print("метод\tмакс\tсредн")
print(f"лин\t{e1.max():.6f}\t{e1.mean():.6f}")
print(f"лаг\t{e2.max():.6f}\t{e2.mean():.6f}")
print(f"scipy\t{e3.max():.6f}\t{e3.mean():.6f}")

print()
for i in range(0, len(xx), 20):
    print(f"{xx[i]:.3f}  {yy[i]:.4f}  {ylin[i]:.4f}  {e1[i]:.6f}  {ylag[i]:.4f}  {e2[i]:.6f}")

plt.plot(xx, yy, 'k', label='f(x)')
plt.plot(xx, ylin, '--', label='линейная')
plt.plot(xx, ylag, ':', label='лагранж')
plt.plot(x, y, 'o')
plt.legend()
plt.grid()
plt.savefig('plot.png')
plt.show()