import numpy as np
from decimal import Decimal


def task1():
    print("--- Задача 1. Инвентаризация массива ---")

    a = np.arange(60).reshape(3, 4, 5)

    print("shape:", a.shape)
    print("ndim:", a.ndim)
    print("size:", a.size)
    print("dtype:", a.dtype)
    print("strides:", a.strides)
    print("C_CONTIGUOUS:", a.flags.c_contiguous)

    print("Вывод: strides задаёт шаг в байтах по каждой оси.")
    print("Количество элементов равно 3 * 4 * 5 = 60.")
    print()


def task2():
    print("--- Задача 2. int vs float ---")

    a = np.array([1, 2, 3, 4])

    print("a / 2:", a / 2)
    print("a // 2:", a // 2)
    print("a / 2.0:", a / 2.0)

    print("a.dtype:", a.dtype)
    print("(a / 2).dtype:", (a / 2).dtype)
    print("(a // 2).dtype:", (a // 2).dtype)
    print("Исходный массив:", a)

    b = np.array([1, 2, 3], dtype=np.int8)

    print("b + 127:", b + 127)
    print("dtype:", (b + 127).dtype)

    print("Вывод: деление создаёт новый массив и не меняет исходный.")
    print("Тип int8 хранит числа от -128 до 127.")
    print("При переполнении массива значения циклически переходят через границу диапазона.")
    print()


def task3():
    print("--- Задача 3. float32 vs float64 ---")

    a = float(np.float32(0.1))
    b = float(np.float64(0.1))

    e32 = a - 0.1
    e64 = b - 0.1

    print("float32 repr:", repr(e32))
    print("float64 repr:", repr(e64))

    print(f"float32: {e32:.20e}")
    print(f"float64: {e64:.20e}")

    if e64 != 0:
        print("Отношение ошибок:", abs(e32 / e64))
    else:
        print("Отношение не определено: ошибка float64 относительно Python float равна нулю.")

    exact = Decimal("0.1")
    d32 = abs(Decimal.from_float(a) - exact)
    d64 = abs(Decimal.from_float(b) - exact)

    print("Ошибка float32 относительно точного 0.1:", d32)
    print("Ошибка float64 относительно точного 0.1:", d64)
    print(f"Отношение истинных ошибок: {d32 / d64:.6e}")

    print("Вывод: float32 экономит память, но имеет меньшую точность.")
    print("Для чувствительных вычислений предпочтителен float64.")
    print()


def task4():
    print("--- Задача 4. Явный dtype ---")

    arrays = [
        np.zeros((2, 3), dtype=np.float64),
        np.zeros((2, 3), dtype=np.float32),
        np.ones((2, 3), dtype=np.int16),
        np.full((2, 3), 7, dtype=np.uint8)
    ]

    for a in arrays:
        print(a)
        print("dtype:", a.dtype, "nbytes:", a.nbytes)

    a64 = np.zeros((1000, 1000), dtype=np.float64)
    a32 = np.zeros((1000, 1000), dtype=np.float32)

    print("float64:", a64.nbytes, "байт")
    print("float32:", a32.nbytes, "байт")
    print("Экономия:", a64.nbytes - a32.nbytes, "байт")

    print("Вывод: float32 занимает вдвое меньше памяти.")
    print("Выбор типа зависит от требований к точности и объёму данных.")
    print()




def task5():
    print("--- Задача 5. Цепочка reshape ---")

    a = np.arange(24)
    current = a

    for shape in [(4, 6), (2, 3, 4), (2, 2, 6), (24,)]:
        current = current.reshape(shape)

        print("shape:", current.shape)
        print("Данные сохранены:", np.array_equal(a, current.ravel()))
        print("Общая память:", np.shares_memory(a, current))

    print("Вывод: reshape изменяет форму массива без потери элементов.")
    print("Копирование необходимо, если новую форму нельзя получить изменением strides.")
    print()


def task6():
    print("--- Задача 6. flatten vs ravel ---")

    M = np.arange(12).reshape(3, 4)

    f = M.flatten()
    r = M.ravel()

    print("Исходный массив:")
    print(M)

    print("f.base is None:", f.base is None)
    print("r.base is not None:", r.base is not None)

    print("flatten использует общую память:", np.shares_memory(M, f))
    print("ravel использует общую память:", np.shares_memory(M, r))

    f[0] = 999

    print("После изменения flatten:")
    print(M)

    r[1] = 888

    print("После изменения ravel:")
    print(M)

    print("Вывод: flatten всегда создаёт независимую копию.")
    print("ravel возвращает представление массива, если это возможно.")
    print("Для безопасного изменения данных следует использовать копию.")
    print()


def task7():
    print("--- Задача 7. newaxis, squeeze, transpose ---")

    v = np.arange(5)

    column = v[:, None]
    row = v[None, :]
    squeezed = np.squeeze(column)
    transposed = np.arange(6).reshape(2, 3).T

    print("Исходный вектор:", v)

    print("v[:, None]:", column.shape)
    print(column)
    print("Добавлена ось столбца.")

    print("v[None, :]:", row.shape)
    print(row)
    print("Добавлена ось строки.")

    print("squeeze:", squeezed.shape)
    print(squeezed)
    print("Удалена ось длины 1.")

    print("Транспонирование:", transposed.shape)
    print(transposed)
    print("Строки и столбцы поменялись местами.")

    result = v[:, None] + v[None, :]

    print("Попарные суммы:")
    print(result)
    print("shape:", result.shape)

    print("Вывод: broadcasting позволяет складывать столбец и строку без циклов.")
    print("Получается матрица попарных сумм размером 5 на 5.")
    print()


def task8():
    print("--- Задача 8. Транспонирование без копии ---")

    A = np.arange(6).reshape(2, 3)
    B = A.T

    print("A:")
    print(A)

    print("B:")
    print(B)

    print("B.base is not None:", B.base is not None)
    print("Общая память:", np.shares_memory(A, B))

    print("A.strides:", A.strides)
    print("B.strides:", B.strides)

    B[0, 1] = 999

    print("A после изменения B:")
    print(A)

    print("B после изменения:")
    print(B)

    print("Вывод: транспонирование меняет порядок осей и strides.")
    print("Данные остаются в общей памяти, поэтому изменение B влияет на A.")
    print()




def task9():
    print("--- Задача 9. Поэлементное и матричное умножение ---")

    A = np.arange(6).reshape(2, 3)
    B = np.arange(6).reshape(3, 2)

    operations = [
        ("A @ B", A @ B),
        ("A.T @ B.T", A.T @ B.T),
        ("A * A", A * A)
    ]

    for name, result in operations:
        print(name)
        print(result)
        print("shape:", result.shape)

    try:
        print(A * B)
    except ValueError as error:
        print("A * B: несовместимые формы массивов")
        print(error)

    D = np.diag([2, 3, 4])

    print("Диагональная матрица:")
    print(D)

    print("D * D:")
    print(D * D)

    print("D @ D:")
    print(D @ D)

    print("Результаты совпадают:", np.array_equal(D * D, D @ D))

    print("Вывод: оператор * выполняет поэлементное умножение.")
    print("Оператор @ выполняет матричное умножение.")
    print("Для диагональных матриц одинаковой формы результаты совпадают.")
    print()


def task10():
    print("--- Задача 10. axis=0 vs axis=1 ---")

    M = np.arange(12).reshape(3, 4)

    print("Исходная матрица:")
    print(M)

    print("sum(axis=0):", M.sum(axis=0))
    print("Суммы элементов каждого столбца.")

    print("sum(axis=1):", M.sum(axis=1))
    print("Суммы элементов каждой строки.")

    print("mean(axis=0):", M.mean(axis=0))
    print("Средние значения по столбцам.")

    print("mean(axis=1):", M.mean(axis=1))
    print("Средние значения по строкам.")

    print("argmax(axis=0):", M.argmax(axis=0))
    print("Индексы максимальных элементов в каждом столбце.")

    print("argmax(axis=1):", M.argmax(axis=1))
    print("Индексы максимальных элементов в каждой строке.")

    example = np.array([[1, 2], [3, 4]])

    print("Проверочный пример:")
    print(example)

    print("axis=0:", example.sum(axis=0))
    print("axis=1:", example.sum(axis=1))

    assert np.array_equal(example.sum(axis=0), [4, 6])
    assert np.array_equal(example.sum(axis=1), [3, 7])

    print("Вывод: axis=0 сворачивает ось строк, оставляя столбцы.")
    print("axis=1 сворачивает ось столбцов, оставляя строки.")
    print()


def task11():
    print("--- Задача 11. keepdims и broadcasting ---")

    X = np.random.default_rng(42).normal(size=(5, 3))

    print("Исходный массив:")
    print(X)

    mean1 = X.mean(axis=0)
    mean2 = X.mean(axis=0, keepdims=True)

    print("Средние без keepdims:", mean1)
    print("shape:", mean1.shape)

    print("Средние с keepdims:", mean2)
    print("shape:", mean2.shape)

    centered1 = X - mean1
    centered2 = X - mean2

    print("X - mean1:", centered1.shape)
    print("X - mean2:", centered2.shape)

    print("Результаты совпадают:", np.allclose(centered1, centered2))

    std1 = X.std(axis=1)
    std2 = X.std(axis=1, keepdims=True)

    print("std без keepdims:", std1)
    print("shape:", std1.shape)

    print("std с keepdims:", std2)
    print("shape:", std2.shape)

    X_norm = (
        X - X.mean(axis=1, keepdims=True)
    ) / X.std(axis=1, keepdims=True)

    print("Нормированные строки:")
    print(X_norm)

    print("Средние по строкам:", X_norm.mean(axis=1))
    print("Std по строкам:", X_norm.std(axis=1))

    assert np.allclose(X_norm.mean(axis=1), 0)
    assert np.allclose(X_norm.std(axis=1), 1)

    print("Проверка нормировки пройдена.")

    print("Вывод: keepdims сохраняет свёрнутую ось размером 1.")
    print("Это позволяет применять broadcasting без дополнительных преобразований формы.")
    print()




def task12():
    print("--- Задача 12. Срез и копия ---")

    a = np.arange(10)

    print("Исходный массив:", a)

    b = a[2:5]
    b[0] = 999

    print("Срез b:", b)
    print("Массив a после изменения b:", a)
    print("Общая память:", np.shares_memory(a, b))

    c = a[2:5].copy()
    c[0] = 777

    print("Копия c:", c)
    print("Массив a после изменения c:", a)
    print("Общая память:", np.shares_memory(a, c))

    assert a[2] == 999

    print("Вывод: view экономит память при чтении больших массивов.")
    print("При изменении среза можно случайно испортить исходные данные.")
    print("Для независимого эксперимента следует использовать copy().")
    print()


def task13():
    print("--- Задача 13. Булева маска и fancy indexing ---")

    a = np.random.default_rng(0).normal(size=20)

    print("Исходный массив:", a)

    positive = a[a > 0]
    interval = a[(a > -1) & (a < 1)]
    selected = a[[0, 5, 10, 15]]
    outliers = a[np.abs(a) > 2]

    print("Положительные:", positive)
    print("Количество:", positive.size)

    print("В интервале (-1, 1):", interval)
    print("Количество:", interval.size)

    print("Элементы с индексами 0, 5, 10, 15:", selected)

    print("Выбросы:", outliers)
    print("Количество выбросов:", outliers.size)

    try:
        print(a[a > 0] & (a < 1))
    except (TypeError, ValueError) as error:
        print("Некорректная операция:", error)

    mask = (a > 0) & (a < 1)

    print("Правильная маска:", mask)
    print("Элементы между 0 и 1:", a[mask])

    a[a < 0] = 0

    print("После зануления отрицательных:", a)

    print("Вывод: булева маска выбирает элементы по условию.")
    print("Fancy indexing выбирает элементы по заданным индексам.")
    print("Оператор & объединяет булевы маски, а не выбранные вещественные числа.")
    print()


def task14():
    print("--- Задача 14. Broadcasting и расстояния ---")

    X = np.random.default_rng(1).normal(size=(100, 3))

    X_norm = (X - X.mean(axis=0)) / X.std(axis=0)

    print("Исходная форма:", X.shape)
    print("Форма после нормировки:", X_norm.shape)

    print("Средние:", X_norm.mean(axis=0))
    print("Std:", X_norm.std(axis=0))

    D = np.linalg.norm(X_norm[:, None, :] - X_norm[None, :, :], axis=2)

    print("Форма матрицы расстояний:", D.shape)

    print("Первые 5 строк и столбцов:")
    print(D[:5, :5])

    print("Диагональ равна нулю:", np.allclose(np.diag(D), 0))
    print("Матрица симметрична:", np.allclose(D, D.T))

    assert D.shape == (100, 100)
    assert np.allclose(np.diag(D), 0)
    assert np.allclose(D, D.T)
    assert np.allclose(X_norm.mean(axis=0), 0)
    assert np.allclose(X_norm.std(axis=0), 1)

    print("Вывод: broadcasting позволяет нормировать признаки без циклов.")
    print("Попарные расстояния вычисляются одновременно для всех наблюдений.")
    print("Проверки успешно пройдены.")
    print()


def task15():
    print("--- Задача 15. Обработка измерений датчиков ---")

    rng = np.random.default_rng(42)

    raw = rng.normal(loc=20, scale=2, size=(30, 4))
    raw[7, 2] = 100

    print("1. Характеристики исходных данных")
    print("shape:", raw.shape)
    print("dtype:", raw.dtype)
    print("size:", raw.size)

    print("2. Поиск выбросов")

    mask = np.abs(raw - raw.mean(axis=0)) > 3 * raw.std(axis=0)

    print("Количество выбросов:", np.count_nonzero(mask))
    print("Индексы:", np.argwhere(mask))
    print("Значения:", raw[mask])

    print("3. Замена выбросов")

    clean = raw.copy()
    clean[mask] = np.nan

    print("Количество NaN:", np.count_nonzero(np.isnan(clean)))

    means = np.nanmean(clean, axis=0)
    clean = np.where(np.isnan(clean), means, clean)

    print("Средние без выбросов:", means)
    print("Исправленные значения:", clean[mask])
    print("Осталось NaN:", np.count_nonzero(np.isnan(clean)))
    print("Исходный выброс сохранён:", raw[7, 2])

    print("4. Транспонирование")

    transposed = clean.T
    restored = transposed.T

    print("Форма после T:", transposed.shape)
    print("Восстановленная форма:", restored.shape)
    print("Данные совпадают:", np.array_equal(clean, restored))

    print("5. Ravel и reshape")

    flat = clean.ravel()
    restored = flat.reshape(30, 4)

    print("Форма после ravel:", flat.shape)
    print("Форма после reshape:", restored.shape)
    print("Данные совпадают:", np.array_equal(clean, restored))

    print("6. Статистика датчиков")

    mean = clean.mean(axis=0)
    std = clean.std(axis=0)

    print("Средние:", mean)
    print("Стандартные отклонения:", std)

    print("7. Нормировка")

    normalized = (clean - mean) / std

    print("Первые 5 наблюдений:")
    print(normalized[:5])

    print("Средние после нормировки:", normalized.mean(axis=0))
    print("Std после нормировки:", normalized.std(axis=0))

    assert not np.isnan(clean).any()
    assert raw[7, 2] == 100
    assert np.array_equal(clean, clean.T.T)
    assert np.array_equal(clean, restored)
    assert np.allclose(normalized.mean(axis=0), 0)
    assert np.allclose(normalized.std(axis=0), 1)

    print("Все проверки пройдены.")

    print("Вывод:")
    print("Для очистки данных использована copy(), чтобы сохранить оригинал.")
    print("Транспонирование и изменение формы не требуют явного копирования.")
    print("Broadcasting использован при поиске выбросов, замене NaN и нормировке.")
    print("Неправильный выбор axis или несовместимые формы могут привести к ошибкам.")
    print()


if __name__ == "__main__":
    task1()
    task2()
    task3()
    task4()
    task5()
    task6()
    task7()
    task8()
    task9()
    task10()
    task11()
    task12()
    task13()
    task14()
    task15()
    print("SUCCESS: all 15 NumPy tasks completed")
