
import numpy as np
from pathlib import Path

np.set_printoptions(precision=12, suppress=True)

BASE = Path(__file__).resolve().parent
report = ["# ДЗ № 10. СЛАУ и метод Гаусса", ""]


def emit(text=""):
    print(text)
    report.append(str(text))


def matrix(M):
    emit("```text")
    emit(np.array2string(M))
    emit("```")
    emit()


def table(headers, rows):
    emit("| " + " | ".join(headers) + " |")
    emit("| " + " | ".join(["---"] * len(headers)) + " |")

    for row in rows:
        emit("| " + " | ".join(map(str, row)) + " |")

    emit()


def gauss_solve(A, b, pivoting=True):
    A = np.array(A, dtype=float, copy=True)
    b = np.array(b, dtype=float, copy=True)

    n = len(b)
    M = np.column_stack((A, b))
    swaps = 0

    emit("### Метод Гаусса " + (
        "с pivoting" if pivoting else "без pivoting"
    ))
    emit()
    emit("Начальная расширенная матрица:")
    matrix(M)

    if np.linalg.matrix_rank(A) < n:
        raise ValueError("Матрица вырождена")

    for k in range(n):
        emit(f"Шаг {k+1}")

        pivot = k

        if pivoting:
            pivot = k + np.argmax(np.abs(M[k:, k]))

        if pivot != k:
            M[[k, pivot]] = M[[pivot, k]]
            swaps += 1

            emit(f"Перестановка строк {k+1} и {pivot+1}")
            matrix(M)

        leading = M[k, k]
        emit(f"Ведущий элемент: {leading:.12g}")

        if leading == 0:
            raise ZeroDivisionError(
                "Нулевой ведущий элемент"
            )

        for i in range(k+1, n):
            factor = M[i, k] / leading

            emit(
                f"R{i+1} = R{i+1} "
                f"- ({factor:.12g}) * R{k+1}"
            )

            M[i, k:] -= factor * M[k, k:]
            M[i, k] = 0

            matrix(M)

    emit("Верхнетреугольная матрица:")
    matrix(M)

    x = np.zeros(n)

    emit("Обратный ход:")

    for i in range(n-1, -1, -1):
        x[i] = (
            M[i, -1] - M[i, i+1:n] @ x[i+1:]
        ) / M[i, i]

        emit(f"x{i+1} = {x[i]:.12f}")

    emit(f"Решение: {x}")
    emit(f"Перестановок строк: {swaps}")
    emit()

    return x, swaps


def diagnostics(A):
    det = np.linalg.det(A)
    rank = np.linalg.matrix_rank(A)
    cond = np.linalg.cond(A)

    emit(f"det(A) = {det:.12g}")
    emit(f"rank(A) = {rank}")
    emit(f"cond(A) = {cond:.12g}")
    emit(f"Невырожденная: {rank == A.shape[0]}")
    emit()

    return det, rank, cond


def dominance(A):
    diagonal = np.abs(np.diag(A))
    others = np.sum(np.abs(A), axis=1) - diagonal
    strict = diagonal > others

    rows = []

    for i in range(len(A)):
        rows.append([
            i+1,
            f"{diagonal[i]:.6g}",
            f"{others[i]:.6g}",
            "Да" if strict[i] else "Нет"
        ])

    table(
        ["Строка", "Модуль диагонали",
         "Сумма остальных", "Преобладание"],
        rows
    )

    return bool(np.all(strict))


def error(x, reference):
    return float(np.linalg.norm(x-reference, ord=np.inf))


def residual(A, x, b):
    return float(np.linalg.norm(A @ x-b, ord=np.inf))


def substitution(A, x, b):
    actual = A @ x

    rows = [
        [
            i+1,
            f"{actual[i]:.12f}",
            f"{b[i]:.12f}",
            f"{abs(actual[i]-b[i]):.3e}"
        ]
        for i in range(len(b))
    ]

    table(
        ["Уравнение", "Левая часть",
         "Правая часть", "Невязка"],
        rows
    )


def task1():
    emit("## Задача 1. Перестановка строк и pivoting")
    emit()

    A = np.array([
        [2, 4, -2],
        [1, 3, 1],
        [3, 5, -3]
    ], dtype=float)

    b = np.array([2, 7, 1], dtype=float)

    emit("Расширенная матрица [A | b]:")
    matrix(np.column_stack((A, b)))

    det, rank, cond = diagnostics(A)

    assert rank == 3

    reference = np.linalg.solve(A, b)

    emit(f"Эталон NumPy: {reference}")
    emit()

    x1, swaps1 = gauss_solve(A, b, False)
    x2, swaps2 = gauss_solve(A, b, True)

    table(
        ["Вариант", "Решение",
         "Совпадает с NumPy", "Перестановок"],
        [
            [
                "Без pivoting",
                np.array2string(x1),
                np.allclose(x1, reference),
                swaps1
            ],
            [
                "С pivoting",
                np.array2string(x2),
                np.allclose(x2, reference),
                swaps2
            ]
        ]
    )

    emit("### Проверка решения без pivoting")
    emit()
    substitution(A, x1, b)

    emit("### Проверка решения с pivoting")
    emit()
    substitution(A, x2, b)

    emit(f"Ошибка без pivoting: {error(x1, reference):.3e}")
    emit(f"Ошибка с pivoting: {error(x2, reference):.3e}")
    emit(f"Невязка без pivoting: {residual(A, x1, b):.3e}")
    emit(f"Невязка с pivoting: {residual(A, x2, b):.3e}")
    emit()

    assert np.allclose(x1, reference)
    assert np.allclose(x2, reference)
    assert residual(A, x1, b) < 1e-10
    assert residual(A, x2, b) < 1e-10
    assert swaps2 >= 1

    emit("**Вывод.**")
    emit(
        "На первом шаге pivoting выбирает элемент "
        "a31 = 3 вместо a11 = 2, поскольку его модуль "
        "максимален в первом столбце."
    )
    emit(
        "Деление на 2 также допустимо, но приводит "
        "к большему множителю исключения 3/2."
    )
    emit(
        "В данном эксперименте оба варианта дают "
        "решение, совпадающее с NumPy."
    )
    emit()


def task2():
    emit("## Задача 2. Диагональное преобладание")
    emit()

    A = np.array([
        [10, 2, 1],
        [1, 8, 2],
        [2, 1, 12]
    ], dtype=float)

    B = np.array([
        [1, 2, 10],
        [2, 8, 1],
        [12, 1, 2]
    ], dtype=float)

    b = np.array([13, 11, 15], dtype=float)

    emit(
        "Использованы матрицы из условия: "
        "они различаются, а правые части одинаковы."
    )
    emit()

    rows = []
    errors = {}

    for name, M in [("A", A), ("B", B)]:
        emit(f"### Система {name}")
        emit()

        matrix(np.column_stack((M, b)))

        dominant = dominance(M)
        det, rank, cond = diagnostics(M)

        assert rank == len(b)

        reference = np.linalg.solve(M, b)

        emit(f"Эталон NumPy: {reference}")
        emit()

        x1, swaps1 = gauss_solve(M, b, False)
        x2, swaps2 = gauss_solve(M, b, True)

        e1 = error(x1, reference)
        e2 = error(x2, reference)

        errors[name] = (e1, e2)

        emit(f"Ошибка без pivoting: {e1:.6e}")
        emit(f"Ошибка с pivoting: {e2:.6e}")
        emit(f"Невязка без pivoting: {residual(M, x1, b):.6e}")
        emit(f"Невязка с pivoting: {residual(M, x2, b):.6e}")
        emit()

        emit("Проверка подстановкой без pivoting:")
        emit()
        substitution(M, x1, b)

        emit("Проверка подстановкой с pivoting:")
        emit()
        substitution(M, x2, b)

        rows.append([
            name,
            "Да" if dominant else "Нет",
            f"{det:.6g}",
            f"{cond:.6g}",
            f"{e1:.6e}",
            f"{e2:.6e}"
        ])

        assert np.allclose(x1, reference)
        assert np.allclose(x2, reference)
        assert residual(M, x1, b) < 1e-10
        assert residual(M, x2, b) < 1e-10

    emit("### Сводная таблица")
    emit()

    table(
        ["Система", "Диагональное преобладание",
         "det", "cond", "Ошибка без pivoting",
         "Ошибка с pivoting"],
        rows
    )

    e1, e2 = errors["B"]

    if e2 > 0:
        emit(f"Отношение ошибок B: {e1/e2:.6g}")
    elif e1 > 0:
        emit(
            "Ошибка с pivoting относительно NumPy "
            "равна нулю; конечное отношение не определено."
        )
    else:
        emit(
            "Оба решения B совпали с NumPy "
            "в пределах машинной арифметики."
        )

    emit()
    emit("**Вывод.**")
    emit(
        "Строгое диагональное преобладание системы A "
        "является достаточным условием устойчивого "
        "исключения без перестановок строк."
    )
    emit(
        "В системе B без pivoting первый ведущий "
        "элемент равен 1, хотя доступен элемент 12, "
        "поэтому множители исключения могут быть большими."
    )

    if e2 < e1:
        emit(
            "В эксперименте pivoting уменьшил ошибку "
            "относительно решения NumPy."
        )
    elif e2 == e1:
        emit(
            "В эксперименте ошибки обоих вариантов "
            "оказались одинаковыми."
        )
    else:
        emit(
            "В эксперименте pivoting не уменьшил "
            "измеренную ошибку относительно NumPy."
        )

    emit(
        "Pivoting улучшает численную устойчивость "
        "алгоритма, но не изменяет обусловленность "
        "исходной математической задачи."
    )
    emit()


def main():
    emit("## Цель работы")
    emit()
    emit(
        "Изучить метод Гаусса, частичный выбор "
        "ведущего элемента, диагональное преобладание "
        "и проверку решений СЛАУ."
    )
    emit()

    task1()
    task2()

    emit("## Общий вывод")
    emit()
    emit(
        "Метод Гаусса позволяет решать невырожденные "
        "системы линейных уравнений. Частичный выбор "
        "ведущего элемента уменьшает риск усиления "
        "ошибок округления при исключении."
    )
    emit()

    emit("## Запуск")
    emit()
    emit("```powershell")
    emit("python lesson_10/homework_10.py")
    emit("```")

    (BASE / "report.md").write_text(
        "\n".join(report) + "\n",
        encoding="utf-8"
    )

    print("\nSUCCESS: all 2 tasks completed")
    print("SUCCESS: NumPy verification passed")
    print("SUCCESS: report.md generated")


if __name__ == "__main__":
    main()
