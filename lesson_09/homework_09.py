
import math
import numpy as np
import matplotlib.pyplot as plt
import mpmath as mp
from pathlib import Path

EPS = 1e-10
MAX_ITER = 100
mp.mp.dps = 60

BASE = Path(__file__).resolve().parent
SCREENS = BASE / "screens"
SCREENS.mkdir(exist_ok=True)

report = ["# ДЗ № 9. Метод Ньютона и метод секущих", ""]


def emit(text=""):
    print(text)
    report.append(str(text))


def table(headers, rows):
    emit("| " + " | ".join(headers) + " |")
    emit("| " + " | ".join(["---"] * len(headers)) + " |")

    for row in rows:
        emit("| " + " | ".join(map(str, row)) + " |")

    emit()


def bisection(f, a, b, eps=EPS):
    history = []
    fa, fb = f(a), f(b)

    if fa == 0:
        return a, 0, history, True
    if fb == 0:
        return b, 0, history, True
    if fa * fb > 0:
        raise ValueError("Нет смены знака")

    for i in range(1, MAX_ITER + 1):
        c = a + (b - a) / 2
        fc = f(c)

        history.append((i, a, b, c, fc, b-a))

        if fc == 0 or (b-a)/2 <= eps:
            return c, i, history, True

        if fa * fc < 0:
            b = c
        else:
            a = c
            fa = fc

    return c, MAX_ITER, history, False


def newton(f, df, x0, eps=EPS):
    history = []
    x = float(x0)

    if f(x) == 0:
        return x, 0, history, True

    for i in range(1, MAX_ITER + 1):
        fx, dfx = f(x), df(x)

        if abs(dfx) < 1e-15:
            return x, i-1, history, False

        step = -fx / dfx
        xn = x + step

        history.append((i, x, fx, dfx, step, xn))

        if not math.isfinite(xn):
            return xn, i, history, False

        if f(xn) == 0 or (
            abs(step) <= eps and abs(f(xn)) <= eps
        ):
            return xn, i, history, True

        x = xn

    return x, MAX_ITER, history, False


def secant(f, x0, x1, eps=EPS):
    history = []
    x0, x1 = float(x0), float(x1)

    if f(x0) == 0:
        return x0, 0, history, True
    if f(x1) == 0:
        return x1, 0, history, True

    for i in range(1, MAX_ITER + 1):
        f0, f1 = f(x0), f(x1)
        denominator = f1 - f0

        if denominator == 0:
            return x1, i-1, history, False

        step = -f1 * (x1-x0) / denominator
        x2 = x1 + step

        history.append((i, x0, x1, f0, f1, step, x2))

        if not math.isfinite(x2):
            return x2, i, history, False

        if f(x2) == 0 or (
            abs(step) <= eps and abs(f(x2)) <= eps
        ):
            return x2, i, history, True

        x0, x1 = x1, x2

    return x1, MAX_ITER, history, False


def print_history(method, history):
    emit(f"### Журнал: {method}")

    headers = {
        "Ньютон": ["k", "x", "f(x)", "f'(x)", "Шаг", "x_next"],
        "Секущие": ["k", "x0", "x1", "f(x0)", "f(x1)", "Шаг", "x_next"],
        "Бисекция": ["k", "a", "b", "c", "f(c)", "b-a"]
    }

    rows = [
        [row[0]] + [f"{v:.12e}" for v in row[1:]]
        for row in history
    ]

    table(headers[method], rows)


def plot_function(f, a, b, filename, title):
    x = np.linspace(a, b, 1000)

    plt.figure(figsize=(9, 5))
    plt.plot(x, f(x), label="f(x)")
    plt.axhline(0, color="black", linewidth=1)
    plt.axvline(0, color="gray", linewidth=1)
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.title(title)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(SCREENS / filename, dpi=150)
    plt.close()

    emit(f"![{title}](screens/{filename})")
    emit()


def result_table(results, f):
    rows = []

    for method, start, result in results:
        root, count, history, ok = result

        rows.append([
            method,
            start,
            f"{root:.12f}" if ok else "Не найден",
            count,
            f"{abs(f(root)):.3e}",
            "Сошёлся" if ok else "Не сошёлся"
        ])

    table(
        ["Метод", "Старт", "Корень", "Итераций",
         "Невязка", "Статус"],
        rows
    )


def task1():
    emit("## Задача 1. Сравнение трёх методов")
    emit()

    def f(x):
        return x**3 - 2*x - 5

    def df(x):
        return 3*x**2 - 2

    emit("Уравнение: x³ - 2x - 5 = 0.")
    emit(f"f(2) = {f(2)}, f(3) = {f(3)}.")
    emit("Корень находится на интервале [2, 3].")
    emit(f"Точность: {EPS:.0e}.")
    emit()

    assert f(2)*f(3) < 0

    plot_function(
        f, -1, 3, "task1.png",
        "Задача 1. Локализация корня"
    )

    results = [
        ("Бисекция", "[2, 3]", bisection(f, 2, 3)),
        ("Секущие", "2, 3", secant(f, 2, 3)),
        ("Ньютон", "2", newton(f, df, 2))
    ]

    for method, start, result in results:
        assert result[3]
        print_history(method, result[2])

    result_table(results, f)

    roots = [r[2][0] for r in results]
    difference = max(roots) - min(roots)
    ratio = results[0][2][1] / results[2][2][1]

    emit(f"Различие корней: {difference:.3e}.")
    emit(f"Совпадение до 1e-10: {difference <= EPS}.")
    emit()

    emit("**Вывод.**")
    emit(
        f"Ньютон потребовал в {ratio:.2f} раза меньше "
        "итераций, чем бисекция."
    )
    emit(
        "Корни совпадают в пределах заданной точности."
        if difference <= EPS else
        "Различие корней превышает заданную точность."
    )
    emit("Метод секущих не требует аналитической производной.")
    emit()

    assert difference <= EPS


def task2():
    emit("## Задача 2. Неудачное начальное приближение")
    emit()

    def f(x):
        return x**3 - 2*x + 2

    def df(x):
        return 3*x**2 - 2

    emit("Уравнение: x³ - 2x + 2 = 0.")
    emit()

    plot_function(
        f, -3, 3, "task2.png",
        "Задача 2. График функции"
    )

    critical = math.sqrt(2/3)

    emit(f"f(-sqrt(2/3)) = {f(-critical):.8f}.")
    emit(f"f(sqrt(2/3)) = {f(critical):.8f}.")
    emit(
        "Оба экстремума положительны, поэтому "
        "полином имеет один действительный корень."
    )
    emit()

    results = [
        ("Ньютон", "0", newton(f, df, 0)),
        ("Ньютон", "-2", newton(f, df, -2)),
        ("Секущие", "-2, -1", secant(f, -2, -1)),
        ("Бисекция", "[-2, -1]", bisection(f, -2, -1))
    ]

    for method, start, result in results:
        emit(f"Начальное приближение: {start}")
        emit()
        print_history(method, result[2])

    result_table(results, f)

    assert not results[0][2][3]
    assert all(r[2][3] for r in results[1:])

    roots = [r[2][0] for r in results[1:]]
    assert max(roots) - min(roots) <= EPS

    emit("**Вывод.**")
    emit(
        "При старте x0 = 0 метод Ньютона "
        "зацикливается: 0 -> 1 -> 0."
    )
    emit(
        "Производная принимает значения -2 и 1, "
        "а шаги равны +1 и -1: причиной несходимости "
        "является цикл, а не нулевая производная."
    )
    emit(
        "При старте -2 Ньютон сходится, "
        "как и секущие с бисекцией."
    )
    emit()


def task3():
    emit("## Задача 3. Уравнение с параметром")
    emit()
    emit("Уравнение: cos(x) - k*x = 0, k > 0.")
    emit()

    def make_functions(k):
        def f(x):
            return math.cos(x) - k*x

        def df(x):
            return -math.sin(x) - k

        return f, df

    f, df = make_functions(0.5)

    emit("### Сравнение методов при k = 0.5")
    emit()
    emit(f"f(0) = {f(0):.8f}.")
    emit(f"f(2) = {f(2):.8f}.")
    emit()

    assert f(0)*f(2) < 0

    results = [
        ("Бисекция", "[0, 2]", bisection(f, 0, 2)),
        ("Секущие", "0, 2", secant(f, 0, 2)),
        ("Ньютон", "0", newton(f, df, 0))
    ]

    for method, start, result in results:
        assert result[3]
        print_history(method, result[2])

    result_table(results, f)

    roots = [r[2][0] for r in results]
    assert max(roots) - min(roots) <= EPS

    emit("### Влияние параметра k")
    emit()

    rows = []
    k_values = [0.5, 1, 2, 5]
    k_counts = []

    for k in k_values:
        f, df = make_functions(k)
        root, count, history, ok = newton(f, df, 0)

        assert ok

        emit(f"k = {k}")
        emit()
        print_history("Ньютон", history)

        rows.append([k, f"{root:.12f}", count])
        k_counts.append(count)

    table(["k", "Корень", "Итераций Ньютона"], rows)

    emit("### Влияние точности")
    emit()

    f, df = make_functions(0.5)

    exact = mp.findroot(
        lambda x: mp.cos(x) - mp.mpf("0.5")*x,
        (0, 2)
    )

    emit(f"Эталонный корень: {mp.nstr(exact, 40)}.")
    emit()

    eps_values = [1e-4, 1e-8, 1e-12]
    eps_counts = []
    rows = []

    for eps in eps_values:
        root, count, history, ok = newton(f, df, 0, eps)
        assert ok

        error = abs(mp.mpf(root) - exact)

        emit(f"Точность: {eps:.0e}")
        emit()
        print_history("Ньютон", history)

        rows.append([
            f"{eps:.0e}",
            count,
            f"{float(error):.6e}"
        ])

        eps_counts.append(count)

    table(
        ["Точность", "Итераций", "Фактическая ошибка"],
        rows
    )

    plt.figure(figsize=(8, 5))
    plt.plot(k_values, k_counts, marker="o")
    plt.xlabel("Параметр k")
    plt.ylabel("Число итераций")
    plt.title("Влияние параметра k")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(SCREENS / "task3_k.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.plot(
        [-math.log10(e) for e in eps_values],
        eps_counts,
        marker="o"
    )
    plt.xlabel("-log10(epsilon)")
    plt.ylabel("Число итераций")
    plt.title("Влияние точности")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(SCREENS / "task3_eps.png", dpi=150)
    plt.close()

    emit("![Влияние параметра](screens/task3_k.png)")
    emit()
    emit("![Влияние точности](screens/task3_eps.png)")
    emit()

    emit("**Вывод.**")
    emit(
        f"При изменении k от 0.5 до 5 число итераций "
        f"изменилось с {k_counts[0]} до {k_counts[-1]}."
    )
    emit(
        f"При ужесточении точности от 1e-4 до 1e-12 "
        f"число итераций изменилось с {eps_counts[0]} "
        f"до {eps_counts[-1]}."
    )
    emit(
        "Квадратичная сходимость Ньютона вблизи простого "
        "корня означает приблизительное удвоение числа "
        "верных цифр на каждом шаге, а не строго "
        "постоянную прибавку итераций."
    )
    emit()


def main():
    emit("## Цель работы")
    emit()
    emit(
        "Сравнить методы решения нелинейных уравнений, "
        "исследовать сходимость, влияние начального "
        "приближения и заданной точности."
    )
    emit()

    task1()
    task2()
    task3()

    emit("## Общий вывод")
    emit()
    emit(
        "Метод Ньютона эффективен при удачном начальном "
        "приближении. Метод секущих позволяет обходиться "
        "без аналитической производной. Бисекция "
        "гарантированно сужает интервал при непрерывности "
        "функции и смене знака."
    )
    emit()

    emit("## Запуск")
    emit()
    emit("```powershell")
    emit("python lesson_09/homework_09.py")
    emit("```")

    (BASE / "report.md").write_text(
        "\n".join(report) + "\n",
        encoding="utf-8"
    )

    print("\nSUCCESS: all 3 tasks completed")
    print("SUCCESS: report.md generated")
    print("SUCCESS: all graphs saved")


if __name__ == "__main__":
    main()
