
import math
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parent
SCREENS = BASE / "screens"
SCREENS.mkdir(exist_ok=True)

report = [
    "# ДЗ № 8. Локализация корня и метод половинного деления",
    ""
]


def emit(text=""):
    print(text)
    report.append(str(text))


def table(headers, rows):
    emit("| " + " | ".join(headers) + " |")
    emit("| " + " | ".join(["---"] * len(headers)) + " |")

    for row in rows:
        emit("| " + " | ".join(map(str, row)) + " |")

    emit()


def bisection(f, a, b, eps=1e-6, max_iter=100):
    history = []

    if a >= b or eps <= 0 or max_iter <= 0:
        raise ValueError("Некорректные параметры")

    fa, fb = f(a), f(b)

    if fa == 0:
        return a, history, 0.0

    if fb == 0:
        return b, history, 0.0

    if fa * fb > 0:
        raise ValueError("Нет смены знака")

    for k in range(1, max_iter+1):
        c = a + (b-a)/2
        fc = f(c)

        history.append((k, a, b, c, fc, b-a))

        if fc == 0:
            return c, history, 0.0

        if fa * fc < 0:
            b = c
        else:
            a = c
            fa = fc

        root = a + (b-a)/2

        if b-a < eps and abs(f(root)) < eps:
            return root, history, b-a

    raise RuntimeError("Превышен лимит итераций")


def journal(history):
    table(
        ["k", "a", "b", "c", "f(c)", "b-a"],
        [
            [
                k,
                f"{a:.12f}",
                f"{b:.12f}",
                f"{c:.12f}",
                f"{fc:.6e}",
                f"{width:.6e}"
            ]
            for k, a, b, c, fc, width in history
        ]
    )


def save_plot(fig, filename, title):
    fig.tight_layout()

    fig.savefig(
        SCREENS / filename,
        dpi=150,
        bbox_inches="tight"
    )

    plt.close(fig)

    emit(f"![{title}](screens/{filename})")
    emit()


def task1():
    emit("## Задача 1. Базовая бисекция с журналом")
    emit()

    def f(x):
        return x**3 - 2*x - 5

    a, b = 2, 3
    eps = 1e-6

    emit("Уравнение: x³ - 2x - 5 = 0.")
    emit(f"f(2) = {f(a)}.")
    emit(f"f(3) = {f(b)}.")
    emit("Смена знака подтверждена.")
    emit()

    assert f(a)*f(b) < 0

    root, history, width = bisection(
        f, a, b, eps
    )

    emit("### Журнал итераций")
    emit()

    journal(history)

    residual = abs(f(root))
    count = len(history)

    theoretical = math.log2((b-a)/eps)
    theoretical_count = math.floor(theoretical)+1

    first_small = next(
        (
            k for k, left, right, c, fc, w
            in history
            if w/2 < eps or fc == 0
        ),
        None
    )

    emit(f"Корень: {root:.12f}")
    emit(f"Невязка: {residual:.6e}")
    emit(f"Финальная длина интервала: {width:.6e}")
    emit(f"Число итераций: {count}")
    emit(f"Теоретическая оценка: {theoretical:.6f}")
    emit(f"Теоретическое число делений: {theoretical_count}")
    emit(f"Первое сужение до длины меньше eps: {first_small}")
    emit()

    assert residual < eps
    assert width < eps

    emit("**Вывод.**")
    emit(
        f"Длина интервала впервые стала меньше "
        f"1e-6 после {first_small} делений, "
        f"теоретическая оценка даёт {theoretical_count}."
    )
    emit(
        "Фактическое число итераций может быть больше, "
        "поскольку дополнительно проверяется невязка."
    )
    emit()

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.semilogy(
        [row[0] for row in history],
        [row[-1] for row in history],
        "o-",
        label="Длина интервала до деления"
    )

    ax.axhline(
        eps,
        linestyle="--",
        label="Заданная точность"
    )

    ax.set_xlabel("Итерация")
    ax.set_ylabel("Длина интервала")
    ax.set_title("Сходимость метода бисекции")
    ax.grid(True, which="both")
    ax.legend()

    save_plot(
        fig, "task1.png",
        "Сходимость бисекции"
    )


def task2():
    emit("## Задача 2. Все корни на отрезке")
    emit()

    def f(x):
        return x**3 - 4*x

    emit("Уравнение: x³ - 4x = 0.")
    emit("Аналитическое решение: -2, 0, 2.")
    emit()

    table(
        ["x", "f(x)"],
        [[x, f(x)] for x in range(-3, 4)]
    )

    intervals = [
        (-3, -1, -2),
        (-1, 1, 0),
        (1, 3, 2)
    ]

    rows = []
    counts = []

    for a, b, exact in intervals:
        assert f(a)*f(b) < 0

        root, history, width = bisection(
            f, a, b, 1e-8
        )

        error = abs(root-exact)
        count = len(history)

        rows.append([
            f"[{a}, {b}]",
            f"{root:.12f}",
            exact,
            f"{error:.6e}",
            count
        ])

        counts.append(count)

        assert error <= 1e-8

    table(
        [
            "Интервал",
            "Численный корень",
            "Аналитический корень",
            "Абсолютная ошибка",
            "Итераций"
        ],
        rows
    )

    root, history, width = bisection(
        f, -3, 3, 1e-8
    )

    emit(
        f"Бисекция на всём отрезке [-3, 3]: "
        f"корень {root:.12f}, "
        f"итераций {len(history)}."
    )
    emit()

    assert root == 0

    emit("**Вывод.**")
    emit(
        "Для всех трёх локализованных корней "
        "потребовалась одна итерация, поскольку "
        "корни находятся точно в серединах интервалов."
    )
    emit(
        "При запуске на всём отрезке находится только "
        "корень 0, поэтому для поиска всех корней "
        "необходима предварительная локализация."
    )
    emit()

    x = np.linspace(-3, 3, 1000)

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.plot(x, f(x), label="f(x) = x^3 - 4x")
    ax.axhline(0, color="black", linewidth=1)

    ax.scatter(
        [-2, 0, 2],
        [0, 0, 0],
        color="red",
        zorder=5,
        label="Корни"
    )

    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title("Локализация трёх корней")
    ax.grid(True)
    ax.legend()

    save_plot(
        fig, "task2.png",
        "График функции и её корни"
    )


def task3():
    emit("## Задача 3. Влияние точности")
    emit()

    def f(x):
        return math.exp(x) - 3*x

    emit("Уравнение: exp(x) - 3x = 0.")
    emit(f"f(0) = {f(0):.12f}")
    emit(f"f(1) = {f(1):.12f}")
    emit("На интервале [0, 1] есть смена знака.")
    emit()

    assert f(0)*f(1) < 0

    eps_values = [
        1e-2, 1e-4, 1e-6, 1e-8, 1e-10
    ]

    counts = []
    theory = []
    rows = []

    for eps in eps_values:
        root, history, width = bisection(
            f, 0, 1, eps
        )

        count = len(history)
        residual = abs(f(root))

        theoretical = math.floor(
            math.log2(1/eps)
        )+1

        counts.append(count)
        theory.append(theoretical)

        rows.append([
            f"{eps:.0e}",
            count,
            f"{width:.6e}",
            f"{residual:.6e}",
            theoretical,
            f"{root:.12f}"
        ])

        assert width < eps
        assert residual < eps

    table(
        [
            "Точность",
            "Итераций",
            "Финальная длина",
            "Невязка",
            "Теория",
            "Корень"
        ],
        rows
    )

    differences = [
        counts[i+1]-counts[i]
        for i in range(len(counts)-1)
    ]

    emit(f"Прирост числа итераций: {differences}")
    emit(f"Теоретический прирост: {math.log2(100):.6f}")
    emit()

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.semilogx(
        eps_values, counts,
        "o-", label="Эксперимент"
    )

    ax.semilogx(
        eps_values, theory,
        "s--", label="Теория"
    )

    ax.invert_xaxis()
    ax.set_xlabel("Точность epsilon")
    ax.set_ylabel("Число итераций")
    ax.set_title("Зависимость итераций от точности")
    ax.grid(True, which="both")
    ax.legend()

    save_plot(
        fig, "task3.png",
        "Влияние точности на число итераций"
    )

    emit("**Вывод.**")
    emit(
        "Увеличение точности на два порядка требует "
        "примерно 6–7 дополнительных делений, "
        "что соответствует log2(100)."
    )
    emit(
        "Фактические значения могут отличаться "
        "из-за дополнительного контроля невязки."
    )
    emit(
        "Бисекция гарантированно сходится для "
        "непрерывной функции со сменой знака, "
        "но уменьшает длину интервала только "
        "в два раза за итерацию."
    )
    emit()


def main():
    emit("## Цель работы")
    emit()
    emit(
        "Изучить локализацию корней, метод бисекции "
        "и зависимость числа итераций от точности."
    )
    emit()

    task1()
    task2()
    task3()

    emit("## Общий вывод")
    emit()
    emit(
        "Метод половинного деления обеспечивает "
        "надёжный поиск корня при выполнении условий "
        "непрерывности и смены знака. Число итераций "
        "растёт логарифмически при уменьшении epsilon."
    )
    emit()

    emit("## Запуск")
    emit()
    emit("    python lesson_08/homework_08.py")

    (BASE / "report.md").write_text(
        "\n".join(report) + "\n",
        encoding="utf-8"
    )

    print("\nSUCCESS: all 3 tasks completed")
    print("SUCCESS: report.md generated")
    print("SUCCESS: all graphs saved")


if __name__ == "__main__":
    main()
