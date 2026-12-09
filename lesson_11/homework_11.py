
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from itertools import permutations

BASE = Path(__file__).resolve().parent
SCREENS = BASE / "screens"
SCREENS.mkdir(exist_ok=True)

report = ["# ДЗ № 11. Итерационный метод Якоби", ""]

np.set_printoptions(precision=10, suppress=True)


def emit(text=""):
    print(text)
    report.append(str(text))


def table(headers, rows):
    emit("| " + " | ".join(headers) + " |")
    emit("| " + " | ".join(["---"] * len(headers)) + " |")

    for row in rows:
        emit("| " + " | ".join(map(str, row)) + " |")

    emit()


def matrix(A):
    emit("```text")
    emit(np.array2string(A))
    emit("```")
    emit()


def dominance(A, show=True):
    diagonal = np.abs(np.diag(A))
    others = np.sum(np.abs(A), axis=1) - diagonal

    strict = diagonal > others
    weak = diagonal >= others

    if show:
        rows = []

        for i in range(len(A)):
            rows.append([
                i+1,
                f"{diagonal[i]:.6g}",
                f"{others[i]:.6g}",
                "Да" if strict[i] else "Нет",
                "Да" if weak[i] else "Нет"
            ])

        table(
            ["Строка", "Модуль диагонали",
             "Сумма остальных", "Строгое",
             "Нестрогое"],
            rows
        )

        emit(f"Строгое преобладание: {bool(np.all(strict))}")
        emit(f"Нестрогое преобладание: {bool(np.all(weak))}")
        emit()

    return bool(np.all(strict)), bool(np.all(weak))


def spectral_radius(A):
    d = np.diag(A)

    if np.any(d == 0):
        return float("inf")

    B = np.eye(len(A)) - A / d[:, None]

    return float(
        np.max(np.abs(np.linalg.eigvals(B)))
    )


def jacobi(A, b, eps=1e-10, max_iter=50000, x0=None):
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)

    strict, weak = dominance(A, show=False)

    d = np.diag(A).copy()

    if np.any(d == 0):
        raise ValueError("Нулевой диагональный элемент")

    R = A - np.diag(d)

    x = (
        np.zeros(len(b))
        if x0 is None
        else np.array(x0, dtype=float, copy=True)
    )

    history = []

    for k in range(1, max_iter+1):
        xn = (b - R @ x) / d

        step = float(
            np.linalg.norm(xn-x, ord=np.inf)
        )

        residual = float(
            np.linalg.norm(A @ xn-b, ord=np.inf)
        )

        history.append((k, residual, step))

        if not np.all(np.isfinite(xn)):
            return xn, k, history, "Переполнение"

        if residual <= eps and step <= eps:
            return xn, k, history, "Сошёлся"

        if residual > 1e100:
            return xn, k, history, "Расходимость"

        x = xn

    return x, max_iter, history, "Лимит итераций"


def save_history(history, name):
    path = BASE / name

    np.savetxt(
        path,
        np.asarray(history),
        delimiter=",",
        header="iteration,residual,step",
        comments="",
        fmt=["%d", "%.16e", "%.16e"]
    )

    emit(f"[Полный журнал итераций]({name})")
    emit()

    rows = history

    if len(history) > 10:
        rows = history[:5] + history[-5:]

    table(
        ["Итерация", "Невязка", "Шаг"],
        [
            [k, f"{r:.6e}", f"{s:.6e}"]
            for k, r, s in rows
        ]
    )


def plot_history(ax, history, title):
    h = np.asarray(history)

    tiny = np.finfo(float).tiny

    ax.semilogy(
        h[:, 0],
        np.maximum(h[:, 1], tiny),
        label="Невязка"
    )

    ax.semilogy(
        h[:, 0],
        np.maximum(h[:, 2], tiny),
        label="Шаг"
    )

    ax.set_xlabel("Итерация")
    ax.set_ylabel("Норма")
    ax.set_title(title)
    ax.grid(True, which="both")
    ax.legend()


def save_figure(fig, name, title):
    fig.tight_layout()
    fig.savefig(SCREENS / name, dpi=150)
    plt.close(fig)

    emit(f"![{title}](screens/{name})")
    emit()


def poisson_system(n):
    h = 1 / (n+1)

    A = (
        2*np.eye(n)
        - np.eye(n, k=1)
        - np.eye(n, k=-1)
    ) / h**2

    b = np.ones(n)
    nodes = np.arange(1, n+1)*h

    exact = nodes*(1-nodes)/2

    return A, b, nodes, exact


def task1():
    emit("## Задача 1. Уравнение Пуассона")
    emit()
    emit("-u''(x) = 1, u(0) = u(1) = 0.")
    emit("Точное решение: u(x) = x(1-x)/2.")
    emit()

    rows = []
    counts = []
    radii = []

    for n in [20, 50]:
        emit(f"### Размер сетки n = {n}")
        emit()

        A, b, nodes, exact = poisson_system(n)

        emit(f"Размер матрицы: {A.shape}")
        emit(f"Шаг сетки: {1/(n+1):.10f}")
        emit()

        i, j = np.indices(A.shape)

        tridiagonal = bool(
            np.all(A[np.abs(i-j) > 1] == 0)
        )

        emit(f"Трёхдиагональная: {tridiagonal}")
        emit()

        assert tridiagonal

        strict, weak = dominance(A)

        emit(
            "Уточнение условия: строгое преобладание "
            "выполняется только в первой и последней "
            "строках. Во внутренних строках выполняется "
            "равенство диагонали и суммы остальных."
        )
        emit()

        rho = spectral_radius(A)
        radii.append(rho)

        emit(f"Спектральный радиус B_J: {rho:.12f}")
        emit()

        assert rho < 1

        x, count, history, status = jacobi(
            A, b, eps=1e-8, max_iter=50000
        )

        reference = np.linalg.solve(A, b)

        error = float(
            np.linalg.norm(x-exact, ord=np.inf)
        )

        numpy_error = float(
            np.linalg.norm(x-reference, ord=np.inf)
        )

        residual = float(
            np.linalg.norm(A @ x-b, ord=np.inf)
        )

        emit(f"Статус: {status}")
        emit(f"Итераций: {count}")
        emit(f"Максимальная ошибка: {error:.6e}")
        emit(f"Ошибка относительно NumPy: {numpy_error:.6e}")
        emit(f"Невязка: {residual:.6e}")
        emit()

        save_history(
            history, f"task1_n{n}_history.csv"
        )

        assert status == "Сошёлся"
        assert residual <= 1e-8
        assert error <= 1e-8

        rows.append([
            n,
            count,
            f"{error:.6e}",
            f"{rho:.10f}",
            status
        ])

        counts.append(count)

        fig, axes = plt.subplots(
            1, 2, figsize=(13, 5)
        )

        grid = np.linspace(0, 1, 500)

        axes[0].plot(
            grid,
            grid*(1-grid)/2,
            label="Точное решение"
        )

        axes[0].scatter(
            nodes, x,
            s=18,
            label="Метод Якоби"
        )

        axes[0].set_xlabel("x")
        axes[0].set_ylabel("u(x)")
        axes[0].set_title(f"Решение при n = {n}")
        axes[0].grid(True)
        axes[0].legend()

        plot_history(
            axes[1], history,
            f"Сходимость при n = {n}"
        )

        save_figure(
            fig,
            f"task1_n{n}.png",
            f"Решение и сходимость при n = {n}"
        )

    emit("### Сводная таблица")
    emit()

    table(
        ["n", "Итераций", "Максимальная ошибка",
         "Спектральный радиус", "Статус"],
        rows
    )

    emit("**Вывод.**")
    emit(
        f"При увеличении n с 20 до 50 число итераций "
        f"изменилось с {counts[0]} до {counts[1]}."
    )
    emit(
        f"Спектральный радиус вырос с {radii[0]:.8f} "
        f"до {radii[1]:.8f}, приблизившись к единице."
    )
    emit(
        "Поэтому ошибка на каждом шаге уменьшается "
        "медленнее, хотя метод продолжает сходиться."
    )
    emit()


def task2():
    emit("## Задача 2. Перестановка строк и начальное приближение")
    emit()

    A = np.array([
        [1, 2, -3, 1],
        [4, -1, 1, 2],
        [2, 3, 1, -1],
        [1, -2, 3, 5]
    ], dtype=float)

    b = np.array([5, 0, 10, 3], dtype=float)

    eps = 1e-10

    emit("Исходная расширенная матрица:")
    matrix(np.column_stack((A, b)))

    emit("### Диагональное преобладание до перестановки")
    emit()

    dominance(A)

    rho1 = spectral_radius(A)

    emit(f"Спектральный радиус: {rho1:.10f}")
    emit()

    reference = np.linalg.solve(A, b)

    emit(f"Эталон NumPy: {reference}")
    emit()

    emit("### Эксперимент 1. Исходная система")
    emit()

    x1, count1, hist1, status1 = jacobi(
        A, b, eps=eps,
        max_iter=500,
        x0=np.zeros(4)
    )

    emit(f"Статус: {status1}")
    emit(f"Итераций: {count1}")
    emit(f"Последняя невязка: {hist1[-1][1]:.6e}")
    emit()

    save_history(hist1, "task2_original_history.csv")

    fig, ax = plt.subplots(figsize=(9, 5))

    plot_history(
        ax, hist1,
        "Исходная система"
    )

    save_figure(
        fig, "task2_original.png",
        "Сходимость исходной системы"
    )

    emit("### Эксперимент 2. Перестановка строк")
    emit()

    order = [1, 0, 3, 2]

    Ap = A[order]
    bp = b[order]

    emit("Перестановка по условию: 2, 1, 4, 3.")
    emit()

    matrix(np.column_stack((Ap, bp)))

    strict, weak = dominance(Ap)
    rho2 = spectral_radius(Ap)

    emit(f"Спектральный радиус: {rho2:.10f}")
    emit()

    x2, count2, hist2, status2 = jacobi(
        Ap, bp, eps=eps,
        max_iter=500,
        x0=np.zeros(4)
    )

    emit(f"Статус: {status2}")
    emit(f"Итераций: {count2}")
    emit(f"Последняя невязка: {hist2[-1][1]:.6e}")
    emit()

    save_history(hist2, "task2_permuted_history.csv")

    fig, ax = plt.subplots(figsize=(9, 5))

    plot_history(
        ax, hist2,
        "Перестановка из условия"
    )

    save_figure(
        fig, "task2_permuted.png",
        "Сходимость после перестановки"
    )

    emit("### Дополнительная проверка перестановок")
    emit()

    candidates = []

    for perm in permutations(range(4)):
        M = A[list(perm)]

        if np.any(np.diag(M) == 0):
            continue

        rho = spectral_radius(M)
        candidates.append((rho, perm))

    best_rho, best_perm = min(
        candidates, key=lambda item: item[0]
    )

    Ab = A[list(best_perm)]
    bb = b[list(best_perm)]

    strict_exists = any(
        dominance(A[list(perm)], show=False)[0]
        for perm in permutations(range(4))
    )

    emit(
        "Существует перестановка со строгим "
        f"диагональным преобладанием: {strict_exists}."
    )

    emit(
        "Перестановка с минимальным спектральным "
        f"радиусом: {[i+1 for i in best_perm]}."
    )

    emit(f"Минимальный радиус: {best_rho:.10f}")
    emit()

    matrix(np.column_stack((Ab, bb)))
    dominance(Ab)

    if not strict:
        emit(
            "Перестановка, указанная в задании, "
            "не обеспечивает строгого диагонального "
            "преобладания."
        )
        emit()

    if best_rho < 1:
        experiment_A = Ab
        experiment_b = bb

        emit(
            "Для эксперимента с начальными "
            "приближениями используется перестановка "
            "с минимальным спектральным радиусом."
        )
    else:
        experiment_A = Ap
        experiment_b = bp

        emit(
            "Ни одна перестановка строк не обеспечивает "
            "спектральный радиус меньше единицы. "
            "Эксперимент проводится на системе из условия."
        )

    emit()

    emit("### Эксперимент 3. Начальные приближения")
    emit()

    starts = [
        ("Нули", np.zeros(4)),
        ("Единицы", np.ones(4)),
        (
            "Случайный вектор",
            np.random.default_rng(0).normal(size=4)
        )
    ]

    rows = []

    fig, axes = plt.subplots(
        1, 2, figsize=(13, 5)
    )

    for index, (name, x0) in enumerate(starts):
        x, count, history, status = jacobi(
            experiment_A,
            experiment_b,
            eps=eps,
            max_iter=500,
            x0=x0
        )

        err = float(
            np.linalg.norm(x-reference, ord=np.inf)
        )

        emit(f"Начальное приближение: {name}")
        emit(f"x0 = {x0}")
        emit(f"Статус: {status}")
        emit(f"Итераций: {count}")
        emit()

        save_history(
            history,
            f"task2_start_{index+1}_history.csv"
        )

        rows.append([
            name,
            count,
            status,
            f"{history[-1][1]:.6e}",
            f"{err:.6e}"
        ])

        h = np.asarray(history)
        tiny = np.finfo(float).tiny

        axes[0].semilogy(
            h[:, 0],
            np.maximum(h[:, 1], tiny),
            label=name
        )

        axes[1].semilogy(
            h[:, 0],
            np.maximum(h[:, 2], tiny),
            label=name
        )

        if status == "Сошёлся":
            assert np.allclose(x, reference)
            assert history[-1][1] <= eps

    for ax, title in zip(
        axes, ["Невязка", "Шаг"]
    ):
        ax.set_title(title)
        ax.set_xlabel("Итерация")
        ax.set_ylabel("Норма")
        ax.grid(True, which="both")
        ax.legend()

    save_figure(
        fig, "task2_initial.png",
        "Влияние начального приближения"
    )

    table(
        ["Начальное приближение", "Итераций",
         "Статус", "Невязка", "Ошибка"],
        rows
    )

    emit("### Сравнение систем")
    emit()

    table(
        ["Система", "Спектральный радиус",
         "Итераций", "Статус"],
        [
            [
                "Исходная",
                f"{rho1:.10f}",
                count1,
                status1
            ],
            [
                "Переставленная по условию",
                f"{rho2:.10f}",
                count2,
                status2
            ]
        ]
    )

    emit("**Вывод.**")
    emit(
        "Перестановка строк сохраняет решение СЛАУ, "
        "но изменяет итерационную матрицу Якоби "
        "и её спектральный радиус."
    )
    emit(
        "Строгое диагональное преобладание является "
        "достаточным, но не необходимым условием "
        "сходимости."
    )
    emit(
        "При спектральном радиусе меньше единицы "
        "начальное приближение влияет на начальную "
        "ошибку, но не меняет итерационную матрицу "
        "и её асимптотическую скорость сходимости."
    )
    emit()


def main():
    emit("## Цель работы")
    emit()
    emit(
        "Реализовать метод Якоби и исследовать "
        "влияние размера сетки, диагонального "
        "преобладания и начального приближения."
    )
    emit()

    emit(
        "Критерий остановки: норма невязки и "
        "норма шага не превышают epsilon."
    )
    emit()

    task1()
    task2()

    emit("## Общий вывод")
    emit()
    emit(
        "Сходимость метода Якоби определяется "
        "спектральным радиусом итерационной матрицы. "
        "При его приближении к единице скорость "
        "сходимости уменьшается."
    )
    emit()

    emit("## Запуск")
    emit()
    emit("```powershell")
    emit("python lesson_11/homework_11.py")
    emit("```")

    (BASE / "report.md").write_text(
        "\n".join(report) + "\n",
        encoding="utf-8"
    )

    print("\nSUCCESS: all 2 tasks completed")
    print("SUCCESS: iteration histories saved")
    print("SUCCESS: report.md generated")
    print("SUCCESS: all graphs saved")


if __name__ == "__main__":
    main()
