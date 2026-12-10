import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np
import mpmath as mp
mp.mp.dps = 60
import math
import numpy as np
import random
import sys
from decimal import Decimal, getcontext

# Блок №1. Обусловленность задачи

print("--- Задача 1 ---")
cond1 = 0.5
print(f"1. sqrt(x): cond = {cond1}")

cond2 = abs(1 / math.log(1.001))
print(f"2. ln(x): cond = {cond2:.1f}")

cond3 = abs(1.000001 / (1.000001 - 1))
print(f"3. x-1: cond = {cond3:.0f}")

cond4 = 0.0
print(f"4. sin(x): cond = {cond4}")
print("Самая опасная: №3 - вычитание близких чисел\n")

print("--- Задача 2 ---")
a = 1 + 1e-8
b = 1.0
da = 1e-9

f = a - b
f_new = (a + da) - b
df = f_new - f

print(f"f = {f}")
print(f"df = {df}")
print(f"Относительная ошибка результата = {df / f * 100:.0f}%")
print("Вывод: относительное изменение составляет около 10%, что согласуется с теорией.\n")

print("--- Задача 3 ---")
print("eps       сдвиг      отношение")
print("-" * 35)

for eps in [1e-2, 1e-4, 1e-6]:
    shift = math.sqrt(eps)
    print(f"{eps:.0e}    {shift:.4f}     {shift/eps:.0f}")
print("Вывод: сдвиг корня растет как sqrt(eps) -> плохая обусловленность.\n")


print("--- Задача 4 ---")

mp.mp.dps = 60

print("Функция: f(x) = x")
print("Неустойчивый алгоритм: (1e16 + x) - 1e16")
print("Устойчивый алгоритм: x")
print("Число обусловленности: 1")

print(f"{'x':>10} | {'Плохой':>12} | {'Хороший':>12} | {'Ошибка':>12}")

for x in [0.01, 0.1, 0.5, 1.0, 3.0, 10.0, 100.0]:
    bad = (1e16 + x) - 1e16
    good = x
    error = abs(bad - x) / abs(x)

    print(f"{x:10.2f} | {bad:12.4f} | {good:12.4f} | {error:12.4e}")

print("Вывод:")
print("Задача хорошо обусловлена: cond = 1.")
print("Неустойчивый алгоритм теряет малые числа при сложении с большим.")
print("Проблема заключается в алгоритме, а не в самой задаче.")
print()

print("--- Задача 5 ---")
getcontext().prec = 50

def solve_equation(a_val, b_val, c_val):
    a, b, c = Decimal(a_val), Decimal(b_val), Decimal(c_val)
    D = b**2 - 4*a*c
    x2_exact = (-b + D.sqrt()) / (2*a)
    x2_bad = (-float(b_val) + float(D.sqrt())) / (2 * a_val)
    x2_good = (2 * float(c_val)) / (-float(b_val) - float(D.sqrt()))
    err_bad = abs((Decimal(str(x2_bad)) - x2_exact) / x2_exact * 100)
    err_good = abs((Decimal(str(x2_good)) - x2_exact) / x2_exact * 100)
    return float(x2_exact), float(x2_bad), float(err_bad), float(err_good)

print(f"{'b':>8} | {'Ошибка плохого':>15} | {'Ошибка хорошего':>15}")
print("-" * 45)
for b in [10**8, 10**4, 10**12]:
    exact, bad, err_b, err_g = solve_equation(1, b, 1)
    print(f"{b:>8} | {err_b:>14.2e}% | {err_g:>14.2e}%")

print("\nВывод:")
print("В 'плохом' способе при больших b происходит вычитание двух очень близких чисел,")
print("что приводит к катастрофической потере точности. При b=10^8 ошибка уже огромна.\n")

print("--- Задача 6 ---")
getcontext().prec = 50
print(f"{'x':>7} | {'Ошибка плохого':>15} | {'Ошибка хорошего':>15}")
print("-" * 45)

for x in [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]:
    dx = Decimal(str(x))
    exact = (1 - Decimal(str(mp.cos(mp.mpf(str(dx)))))) / (dx**2)
    f_bad = (1 - math.cos(x)) / (x**2)
    f_good = (2 * math.sin(x/2)**2) / (x**2)
    
    err_bad = abs(Decimal(str(f_bad)) - exact) / exact * 100
    err_good = abs(Decimal(str(f_good)) - exact) / exact * 100
    
    print(f"{x:>7.0e} | {float(err_bad):>14.2e}% | {float(err_good):>14.2e}%")

print("\nВывод:")
print("Плохой способ теряет точность из-за вычитания близких чисел (1 - cos x -> 0).")
print("Хороший способ (через sin^2) не имеет этой проблемы и остается точным даже при x=1e-10.\n")

print("--- Задача 7 ---")
getcontext().prec = 50
print(f"{'x':>7} | {'Ошибка плохого':>15} | {'Ошибка хорошего':>15}")
print("-" * 45)

for x in [1e4, 1e8, 1e12, 1e14, 1e16]:
    dx = Decimal(str(x))
    exact = (dx + 1).sqrt() - dx.sqrt()
    f_bad = math.sqrt(x + 1) - math.sqrt(x)
    f_good = 1 / (math.sqrt(x + 1) + math.sqrt(x))
    
    err_bad = abs(Decimal(str(f_bad)) - exact) / exact * 100
    err_good = abs(Decimal(str(f_good)) - exact) / exact * 100
    
    print(f"{x:>7.0e} | {float(err_bad):>14.2e}% | {float(err_good):>14.2e}%")

print("\nВывод:")
print("При росте x ошибка 'плохого' способа растет (пропорционально x).")
print("'Хороший' способ (сопряженное выражение) остается точным.\n")

print("--- Задача 8 ---")
getcontext().prec = 50
print(f"{'x':>7} | {'Ошибка плохого':>15} | {'Ошибка хорошего':>15}")
print("-" * 45)

for x in [1e-2, 1e-8, 1e-12, 1e-16]:
    dx = Decimal(str(x))
    exact = (1 + dx).ln()
    f_bad = math.log(1 + x)
    f_good = math.log1p(x)
    
    if f_bad == 0:
        err_bad_str = "100%"
    else:
        err_bad = abs(Decimal(str(f_bad)) - exact) / exact * 100
        err_bad_str = f"{float(err_bad):.2e}%"
        
    err_good = abs(Decimal(str(f_good)) - exact) / exact * 100
    print(f"{x:>7.0e} | {err_bad_str:>15} | {float(err_good):>14.2e}%")

print("\nВывод:")
print("Функция math.log1p(x) специально создана для вычисления ln(1+x) при малых x.")
print("Она вычисляет логарифм специальным численно устойчивым способом, обходя вычитание (1+x - 1),")
print("которое в обычном math.log(1+x) уничтожает точность. При x=1e-16")
print("обычный способ вообще дает 0 (так как 1 + 1e-16 округляется до 1.0).")
print("Аналогично, math.expm1(x) = exp(x) - 1 и math.hypot(x, y) = sqrt(x^2+y^2)")
print("решают аналогичные проблемы потери точности.\n")

print("--- Задача 9 ---")
getcontext().prec = 50
def sum_loop(arr):
    s = 0.0
    for x in arr: s += x
    return s
def sum_builtin(arr):
    return sum(arr)
def sum_fsum(arr):
    return math.fsum(arr)
print(f"{'n':>7} | {'Ошибка цикла':>15} | {'Ошибка sum':>15} | {'Ошибка fsum':>15}")
print("-" * 65)

for n in [10**5, 10**6, 10**7]:
    arr = [1.0 / k for k in range(1, n + 1)]
    exact = sum(Decimal(1) / Decimal(k) for k in range(1, n + 1))
    
    s_loop = sum_loop(arr)
    s_builtin = sum_builtin(arr)
    s_fsum = sum_fsum(arr)
    err_loop = abs((Decimal(str(s_loop)) - exact) / exact) * 100
    err_builtin = abs((Decimal(str(s_builtin)) - exact) / exact) * 100
    err_fsum = abs((Decimal(str(s_fsum)) - exact) / exact) * 100
    
    print(f"{n:>7} | {float(err_loop):>14.2e}% | {float(err_builtin):>14.2e}% | {float(err_fsum):>14.2e}%")

print("\nВывод:")
print("Наивный цикл накапливает ошибку, так как прибавляет очень маленькие числа к уже большим.")
print("На исследованном диапазоне относительная ошибка не превышает 10^-10.")
print("Функция math.fsum() использует промежуточные частичные суммы для уменьшения ошибок округления.\n")


# Блок 3. Корректная постановка эксперимента

print("\n--- Задача 10 ---")
print("Функция: f(x) = (1 - cos(x)) / x^2, при x = 1e-6\n")
print("а) Меняем x (фиксируем алгоритм - плохой):")
print(f"{'x':>8} | {'Ошибка, %':>15}")
for x in [1e-2, 1e-4, 1e-6, 1e-8]:
    dx = Decimal(str(x))
    exact = (1 - Decimal(str(mp.cos(mp.mpf(str(dx)))))) / (dx**2)
    res = (1 - math.cos(x)) / (x**2)
    err = abs(Decimal(str(res)) - exact) / exact * 100
    print(f"{x:>8.0e} | {float(err):>14.2e}")

print("\nб) Фиксируем x=1e-6 (влияние машинной точности float32 vs float64):")
x_val = 1e-6
dx = Decimal(str(x_val))
exact = (1 - Decimal(str(mp.cos(mp.mpf(str(dx)))))) / (dx**2)
x32 = np.float32(x_val)
res32 = (1 - np.cos(x32)) / (x32**2)
err32 = abs(Decimal(str(res32)) - exact) / exact * 100
print(f"Float32: ошибка = {float(err32):.2e}%")
print(f"Float64: ошибка = {float(err32*0 + (Decimal(str((1 - math.cos(x_val)) / (x_val**2))) - exact) / exact * 100):.2e}%")

print("\nв) Фиксируем x=1e-6 (влияние алгоритма - плохой vs хороший):")
res_bad = (1 - math.cos(x_val)) / (x_val**2)
res_good = (2 * math.sin(x_val/2)**2) / (x_val**2)
err_bad = abs(Decimal(str(res_bad)) - exact) / exact * 100
err_good = abs(Decimal(str(res_good)) - exact) / exact * 100
print(f"Плохой алгоритм (1-cos): {float(err_bad):.2e}%")
print(f"Хороший алгоритм (sin^2): {float(err_good):.2e}%")

print("\nВывод:")
print("1. При уменьшении x растет потеря точности из-за вычитания близких чисел.")
print("2. Машинная точность: переход на float32 увеличивает ошибку на несколько порядков.")
print("3. Устойчивость алгоритма: замена на тригонометрическое тождество убирает ошибку.\n")


print("--- Задача 11 ---")

mp.mp.dps = 60

x = 1e-10

res1 = (1 - math.cos(x)) / x**2
res2 = 2 * (1 - math.cos(x)) / (2 * x**2)

mx = mp.mpf(x)
exact = (1 - mp.cos(mx)) / mx**2

err1 = abs(mp.mpf(res1) - exact) / abs(exact)
err2 = abs(mp.mpf(res2) - exact) / abs(exact)

print(f"Алгоритм 1: {res1}")
print(f"Алгоритм 2: {res2}")
print(f"Результаты совпадают: {res1 == res2}")
print(f"Эталон: {mp.nstr(exact, 30)}")
print(f"Ошибка алгоритма 1: {float(err1):.2%}")
print(f"Ошибка алгоритма 2: {float(err2):.2%}")

print("Вывод:")
print("Оба алгоритма дают одинаковый результат, но ошибаются на 100%.")
print("Причина: потеря точности при вычислении 1 - cos(x).")
print("Совпадение результатов не заменяет проверку по независимому эталону.")
print()

print("--- Задача 12 ---")

xs = np.logspace(2, 16, 15)
errors_bad = []
errors_good = []

mp.mp.dps = 60
eps = np.finfo(float).eps

print("x | Ошибка плохого | Ошибка хорошего")

for x in xs:
    x = float(x)
    mx = mp.mpf(x)
    exact = mp.sqrt(mx + 1) - mp.sqrt(mx)

    bad = math.sqrt(x + 1) - math.sqrt(x)
    good = 1 / (math.sqrt(x + 1) + math.sqrt(x))

    eb = float(abs(mp.mpf(bad) - exact) / abs(exact))
    eg = float(abs(mp.mpf(good) - exact) / abs(exact))

    errors_bad.append(eb)
    errors_good.append(eg)

    print(f"{x:.0e} | {eb:.6e} | {eg:.6e}")

eb = np.array(errors_bad)
mask = (eb > 0) & (eb < 0.1)

slope = np.polyfit(
    np.log10(xs[mask]),
    np.log10(eb[mask]),
    1
)[0]

print(f"Экспериментальный наклон: {slope:.3f}")
print("Теоретический наклон: 1.0")
print(f"Отклонение наклона: {abs(slope - 1):.3f}")

plt.figure(figsize=(10, 6))
plt.loglog(xs, errors_bad, "o-", label="Неустойчивый")
plt.loglog(xs, errors_good, "s-", label="Устойчивый")
plt.loglog(xs, eps * xs, "--", label="Теория: eps * x")

plt.xlabel("x")
plt.ylabel("Относительная погрешность")
plt.title("Задача 12. Устойчивость алгоритмов")
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.tight_layout()

folder = Path(__file__).parent / "screens"
folder.mkdir(exist_ok=True)

plt.savefig(folder / "task12.png", dpi=150)
plt.close()

print("График сохранён: screens/task12.png")
print("Вывод: ошибка неустойчивого алгоритма растёт с x.")
print("Теоретический наклон равен единице.")
print("Диапазон позволяет определить тенденцию роста ошибки.")
print()

print("--- Задача 13 ---")
print(f"Версия Python: {sys.version.split()[0]}")
print(f"Версия NumPy:  {np.__version__}\n")

def run_experiment(seed):
    random.seed(seed)
    arr_rand = [random.random() for _ in range(10**5)]
    
    rng = np.random.default_rng(seed)
    arr_np = rng.random(10**5)
    
    sum_builtin_rand = sum(arr_rand)
    sum_fsum_rand = math.fsum(arr_rand)
    sum_np_rand = np.sum(arr_rand)
    
    sum_builtin_np = sum(arr_np)
    sum_fsum_np = math.fsum(arr_np)
    sum_np_np = np.sum(arr_np)
    
    return (sum_builtin_rand, sum_fsum_rand, sum_np_rand, 
            sum_builtin_np, sum_fsum_np, sum_np_np)

res1 = run_experiment(42)
res2 = run_experiment(42)
res3 = run_experiment(43)

print(f"С seed=42 (1-й раз): {res1[:3]}")
print(f"С seed=42 (2-й раз): {res2[:3]}")
print(f"Результаты совпадают: {res1 == res2}\n")

print(f"С seed=43 (1-й раз): {res3[:3]}")
print(f"Результаты НЕ совпадают с seed=42: {res1 != res3}")

print("\nВывод:")
print("При фиксированном seed результаты полностью воспроизводятся.")
print("При смене seed данные меняются, и результаты сумм расходятся.")
print("Без фиксации seed эксперимент невозможно повторить - он невоспроизводим.\n")

print("--- Задача 14 ---")
values = [
    ("Большие (1e300)", 1e300),
    ("Маленькие (1e-300)", 1e-300),
    ("Ноль", 0.0),
    ("Денормализованные (1e-320)", 1e-320),
    ("Бесконечность (inf)", float('inf')),
    ("Не число (nan)", float('nan'))
]

print(f"{'Тип значения':<30} | {'Сумма (sum)':>15} | {'Сумма (fsum)':>15}")
print("-" * 70)

for name, val in values:
    arr = [val] * 10 
    s_builtin = sum(arr)
    try:
        s_fsum = math.fsum(arr)
    except Exception as e:
        s_fsum = f"Ошибка: {e}"
        
    print(f"{name:<30} | {str(s_builtin):>15} | {str(s_fsum):>15}")


mixed = [float('inf'), float('-inf')]

print(f"sum: {sum(mixed)}")

try:
    print(f"fsum: {math.fsum(mixed)}")
except ValueError as e:
    print(f"fsum: {e}")






print("Вывод:")
print("Оба способа возвращают nan при наличии NaN.")
print("Одинаковые бесконечности не вызывают ошибку.")
print("При сложении +inf и -inf sum возвращает nan.")
print("Функция math.fsum вызывает ValueError.")

# Задача 15. Полный корректный эксперимент

print()
print("--- Задача 15 ---")
print("Цель: исследовать устойчивость вычисления ln(1+x).")
print("Плохой алгоритм: math.log(1+x).")
print("Хороший алгоритм: math.log1p(x).")
print("Эталон: mpmath, точность 60 знаков.")
print()

mp.mp.dps = 60

xs = np.logspace(-16, -2, 15)
errors_bad = []
errors_good = []

print(f"{'x':>10} | {'Плохой':>14} | {'Хороший':>14} | {'Эталон':>14} | {'Ошибка 1':>12} | {'Ошибка 2':>12}")
print("-" * 100)

for x in xs:
    x = float(x)

    exact = mp.log1p(mp.mpf(x))
    bad = math.log(1 + x)
    good = math.log1p(x)

    eb = float(abs(mp.mpf(bad) - exact) / abs(exact))
    eg = float(abs(mp.mpf(good) - exact) / abs(exact))

    errors_bad.append(eb)
    errors_good.append(eg)

    print(f"{x:10.0e} | {bad:14.6e} | {good:14.6e} | {float(exact):14.6e} | {eb:12.4e} | {eg:12.4e}")

plt.figure(figsize=(10, 6))
plt.loglog(xs, errors_bad, "o-", label="math.log(1+x)")
plt.loglog(xs, errors_good, "s-", label="math.log1p(x)")

plt.xlabel("x")
plt.ylabel("Относительная погрешность")
plt.title("Задача 15. Устойчивость вычисления логарифма")
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.tight_layout()

folder = Path(__file__).parent / "screens"
folder.mkdir(exist_ok=True)

plt.savefig(folder / "task15.png", dpi=150)
plt.close()

acceptable = [
    float(x) for x, err in zip(xs, errors_bad)
    if err <= 0.01
]

print()
print("Результаты эксперимента:")

if acceptable:
    print(f"Минимальный проверенный x с ошибкой <= 1%: {min(acceptable):.0e}")

print(f"Максимальная ошибка плохого алгоритма: {max(errors_bad):.6e}")
print(f"Максимальная ошибка хорошего алгоритма: {max(errors_good):.6e}")

print()
print("Вывод:")
print("При малых x выражение 1+x округляется, вызывая потерю точности.")
print("Функция log1p позволяет избежать этой проблемы.")
print("Устойчивый алгоритм сохраняет точность, близкую к машинной.")
print("График сохранён: screens/task15.png")

