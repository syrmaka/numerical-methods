import math
import math
from decimal import Decimal, getcontext
import random

# Блок 1. Абсолютная и относительная погрешность


print("--- Задание №1 ---")

pairs = [
    ("3.14 (pi)", 3.14, math.pi),
    ("2.718 (e)", 2.718, math.e),
    ("9.8 (g)", 9.8, 9.81),
    ("0.333 (1/3)", 0.333, 1/3)
]

results = []

for name, approx, exact in pairs:
    ae = abs(approx - exact)
    re_err = ae / abs(exact)
    results.append((name, ae, re_err))
    print(f"{name:15} | {ae:.6f} | {re_err:.4%}")

print("По абсолютной погрешности:")
print([r[0] for r in sorted(results, key=lambda r: r[1])])

print("По относительной погрешности:")
print([r[0] for r in sorted(results, key=lambda r: r[2])])

print("Вывод: лучшее приближение — 2.718, худшее — 9.8.")
print("Порядок остальных пар различается из-за масштаба точных значений.")
print()

print("--- Задание №2 ---")

bridge_error = abs(1247 - 1250)
bolt_error = abs(9.7 - 10)

print(f"Мост: {bridge_error} м, {bridge_error / 1250:.2%}")
print(f"Болт: {bolt_error:.2f} мм, {bolt_error / 10:.2%}")

print("Вывод: абсолютная ошибка моста больше: 3 м против 0.0003 м.")
print("Относительная ошибка болта больше: 3% против 0.24%.")
print("Относительная погрешность учитывает масштаб измерений.")
print()

print("--- Задание №3 ---")

def relative_error(approx, exact):
    if exact == 0:
        return float("inf")
    return abs(approx - exact) / abs(exact)

for name, approx, exact in pairs:
    print(f"{name}: {relative_error(approx, exact):.6e}")

print("Проверка exact=0:", relative_error(1, 0))
print("Вывод: функция возвращает относительную погрешность как долю.")
print("При нулевом эталоне возвращается бесконечность.")
print()

print("--- Задание №4 ---")

x = 47.3
delta = 0.001

lower = x / (1 + delta)
upper = x / (1 - delta)

print(f"Точный интервал: [{lower:.8f}, {upper:.8f}]")
print("Округлённый интервал: [47.25, 47.35]")
print("Вывод: относительная погрешность считается от точного значения.")
print("Поэтому границы вычисляются делением на 1 + delta и 1 - delta.")
print()

print("--- Задание №5 ---")

limit = 0.3 / 0.005

print("Условие: 0.005 * |T| <= 0.3")
print(f"|T| <= {limit:.0f} градусов")
print("Вывод: при |T| < 60 датчик B имеет меньшую границу ошибки.")
print("При |T| = 60 границы равны, а при |T| > 60 лучше датчик A.")
print()
print("--- Задание №6 ---")
numbers = [
    ("0.004520", 4, "4.520e-3"),
    ("1200", 2, "1.2e3"),
    ("1.200", 4, "1.200e0"),
    ("10.03", 4, "1.003e1"),
    ("0.03050", 4, "3.050e-2"),
    ("250000", 2, "2.5e5")
]

print(f"{'Число':<10} | {'Значащих цифр':<15} | {'Экспоненциальная форма'}")
print("-" * 55)
for num, sig, exp in numbers:
    print(f"{num:<10} | {sig:<15} | {exp}")

print("\nВывод:")
print("Запись без экспоненциальной формы неоднозначна для чисел, оканчивающихся на нули")
print("(например, 1200 или 250000). Непонятно, являются ли эти нули значащими.")
print("Экспоненциальная форма (1.2e3) сразу показывает, что значащих цифр две.\n")


print("--- Задание №7 ---")

x = 4.738291
delta = 0.02

print(f"Результат: {x:.2f} ± {delta:.2f}")
print("Значащие цифры записи: 4, 7, 4.")
print("Вывод: оставляем три значащие цифры, округляя до сотых.")
print("Дополнительные разряды создают ложное впечатление точности.")
print()

print("--- Задание №8 ---")

import random

for x in [0.5, 1.5, 2.5, 3.5, -0.5, -1.5, -2.5]:
    print(f"round({x}) = {round(x)}")

rng = random.Random(42)
shift_up = 0.0
shift_even = 0.0

for _ in range(1_000_000):
    x = rng.randint(0, 9) + 0.5
    shift_up += math.floor(x + 0.5) - x
    shift_even += round(x) - x

print(f"Сдвиг обычного округления: {shift_up:+.0f}")
print(f"Сдвиг банковского округления: {shift_even:+.0f}")
print("Вывод: округление вверх создаёт систематическую ошибку.")
print("Банковское округление уменьшает систематический сдвиг.")
print("Это важно при большом количестве финансовых операций.")
print()

print("--- Задание №9 ---")

arr = [1 / k for k in range(1, 101)]
exact = math.fsum(arr)

a = 0.0
b = 0.0

for value in arr:
    a += value
    b += round(value, 3)

ea = abs(a - exact)
eb = abs(b - exact)

print(f"Эталон: {exact:.16f}")
print(f"Без округления: {a:.16f}")
print(f"С округлением: {b:.16f}")

print(f"Ошибка A: {ea:.6e}, относительная: {ea / exact:.6e}")
print(f"Ошибка B: {eb:.6e}, относительная: {eb / exact:.6e}")

if ea > 0:
    print(f"Ошибка увеличилась в {eb / ea:.6e} раз")
else:
    print("Ошибка A равна нулю, отношение не определено.")

print("Вывод: промежуточное округление увеличивает погрешность.")
print("Округлять результат следует после завершения вычислений.")
print()

print("--- Задание №10 ---")
res = 0.1 + 0.2
print(f"0.1 + 0.2 = {res}")
print(f"res == 0.3:      {res == 0.3}")
print(f"math.isclose:    {math.isclose(res, 0.3)}")
print(f"Δ = {abs(res - 0.3):.1e}")
print(f"δ = {abs(res - 0.3) / 0.3 * 100:.1e}%\n")

print("Вывод:")
print("В двоичной системе компьютера число 0.1 — это бесконечная дробь (как 1/3 в десятичной).")
print("Компьютер обрезает её, чтобы сохранить в памяти. Складывая две обрезанные дроби,")
print("мы получаем крошечный 'хвост' в конце, который и дает 0.30000000000000004.\n")


print("--- Задание №11 ---")

import mpmath as mp
mp.mp.dps = 60

a = 1 + 1e-15
b = 1

result = a - b
expected = mp.mpf("1e-15")

error = abs(mp.mpf(result) - expected) / expected

print(f"Разность: {result:.16e}")
print(f"Ожидаемое значение: {float(expected):.16e}")
print(f"Относительная ошибка: {float(error):.6%}")

b = 1e8
d = math.sqrt(b*b - 4)

bad = (-b + d) / 2
good = -2 / (b + d)

mb = mp.mpf("1e8")
exact = -2 / (mb + mp.sqrt(mb**2 - 4))

eb = abs(mp.mpf(bad) - exact) / abs(exact)
eg = abs(mp.mpf(good) - exact) / abs(exact)

print(f"Неустойчивый корень: {bad:.16e}")
print(f"Устойчивый корень: {good:.16e}")
print(f"Эталон: {mp.nstr(exact, 30)}")
print(f"Ошибка плохого способа: {float(eb):.6e}")
print(f"Ошибка хорошего способа: {float(eg):.6e}")

print("Вывод: вычитание близких чисел усиливает ошибки округления.")
print("Преобразование формулы корня позволяет избежать потери точности.")
print()


print("--- Задание №12 ---")

arr = [0.1] * 1_000_000
exact = 100_000.0

total = 0.0

for x in arr:
    total += x

results = [
    ("Цикл", total),
    ("sum", sum(arr)),
    ("math.fsum", math.fsum(arr))
]

print(f"{'Способ':15} | {'Результат':20} | {'Абс. ошибка':15} | {'Отн. ошибка':15}")

for name, value in results:
    ae = abs(value - exact)
    print(f"{name:15} | {value:20.10f} | {ae:15.6e} | {ae / exact:15.6e}")

loop_error = abs(total - exact)

for name, value in results[1:]:
    error = abs(value - exact)

    if error > 0:
        print(f"{name}: уменьшение ошибки в {loop_error / error:.6e} раз")
    else:
        print(f"{name}: ошибка относительно эталона равна нулю")

print("Вывод: наивный цикл накапливает ошибки округления.")
print("sum и math.fsum могут давать более точный результат.")
print()


print("--- Задание №13 ---")

small = [1e-10] * 500_000
large = [1e6] * 500_000

def naive_sum(values):
    total = 0.0
    for value in values:
        total += value
    return total

a = naive_sum(small + large)
b = naive_sum(large + small)
exact = math.fsum(small + large)

print(f"Маленькие -> большие: {a:.10f}")
print(f"Большие -> маленькие: {b:.10f}")
print(f"Эталон:              {exact:.10f}")

ea = abs(a - exact)
eb = abs(b - exact)

print(f"Абсолютная ошибка A: {ea:.10e}")
print(f"Абсолютная ошибка B: {eb:.10e}")
print(f"Относительная ошибка A: {ea / exact:.10e}")
print(f"Относительная ошибка B: {eb / exact:.10e}")

if ea < eb:
    print("Стратегия A точнее.")
elif eb < ea:
    print("Стратегия B точнее.")
else:
    print("В данном эксперименте ошибки одинаковы.")

print("Вывод: малые числа могут поглощаться при сложении с большими.")
print("Порядок суммирования влияет на накопление погрешности.")
print()



# Задача 14
import matplotlib.pyplot as plt
from pathlib import Path

print("--- Задание №14 ---")

x = 1.0
factor = 1.0001
steps = []
errors = []

thresholds = {
    1e-9: None,
    1e-6: None,
    1e-3: None
}

for n in range(1, 10_001):
    x *= factor
    exact = math.exp(n * math.log(factor))
    error = abs(x - exact) / abs(exact)

    steps.append(n)
    errors.append(error)

    for threshold in thresholds:
        if thresholds[threshold] is None and error > threshold:
            thresholds[threshold] = n

print(f"Результат: {x:.16f}")
print(f"Эталон: {exact:.16f}")
print(f"Итоговая ошибка: {errors[-1]:.6e}")
print(f"Максимальная ошибка: {max(errors):.6e}")

for threshold, step in thresholds.items():
    if step is None:
        print(f"Порог {threshold:.0e} не превышен")
    else:
        print(f"Порог {threshold:.0e} превышен на шаге {step}")

folder = Path(__file__).parent / "screens"
folder.mkdir(exist_ok=True)

plt.figure(figsize=(10, 6))
plt.plot(steps, errors)
plt.xlabel("Номер итерации")
plt.ylabel("Относительная погрешность")
plt.title("Накопление погрешности при умножении")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(folder / "task14.png", dpi=150)
plt.close()

print("Вывод:")
print("При последовательных умножениях накапливаются ошибки округления.")
print("Скорость накопления оценивается по графику и достигнутым порогам.")
print("График сохранён: screens/task14.png")
print()


# Задача 15
from decimal import Decimal, localcontext

print("--- Задание №15 ---")

n = 1_000_000
balance_float = 0.0
balance_cents = 0

with localcontext() as ctx:
    ctx.prec = 28
    balance_decimal = Decimal("0")
    payment = Decimal("0.01")

    for _ in range(n):
        balance_float += 0.01
        balance_decimal += payment
        balance_cents += 1

    exact = Decimal("10000")
    balance_int = Decimal(balance_cents) / 100

    error_float = abs(Decimal.from_float(balance_float) - exact)
    error_decimal = abs(balance_decimal - exact)
    error_int = abs(balance_int - exact)

    print(f"float:   {balance_float:.12f} руб.")
    print(f"Decimal: {balance_decimal:.12f} руб.")
    print(f"int:     {balance_int:.12f} руб.")

    print(f"Ошибка float: {error_float:.6e} руб.")
    print(f"Ошибка Decimal: {error_decimal:.6e} руб.")
    print(f"Ошибка int: {error_int:.6e} руб.")

    print(f"Относительная ошибка float: {error_float / exact * 100:.6e}%")

print("Вывод:")
print("Тип float накапливает ошибки двоичного представления дробей.")
print("Decimal и целые копейки дают точный денежный результат.")
print("Для бухгалтерских расчётов предпочтительны Decimal или целые единицы.")

