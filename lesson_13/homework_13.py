import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def least_squares_linear(x, y):
    xm = x.mean()
    ym = y.mean()
    a = ((x - xm) * (y - ym)).sum() / ((x - xm)**2).sum()
    b = ym - a * xm
    return a, b

def f_lin(x, a, b):
    return a * x + b

x = np.array([1., 2., 3., 4., 5., 6., 7., 8., 9., 10.])
y = np.array([2.3, 4.1, 5.9, 8.2, 10.1, 11.8, 14.3, 15.9, 18.1, 20.2])

a, b = least_squares_linear(x, y)
ym = a * x + b

p = np.polyfit(x, y, 1)
yp = np.polyval(p, x)

popt, _ = curve_fit(f_lin, x, y)
ys = f_lin(x, *popt)

print("ручной:  a=%.4f  b=%.4f" % (a, b))
print("polyfit: a=%.4f  b=%.4f" % (p[0], p[1]))
print("curve:   a=%.4f  b=%.4f" % (popt[0], popt[1]))

e = y - ym
print("SSE:", (e**2).sum())
print("max err:", abs(e).max())

for i in range(len(x)):
    print(x[i], y[i], ym[i], e[i])

plt.plot(x, y, 'o')
plt.plot(x, ym, 'r')
plt.legend(['данные', 'мнк'])
plt.grid()
plt.savefig('ls_plot.png')
plt.show()