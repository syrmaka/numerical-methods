
import timeit
import tracemalloc
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parent

sizes = [50000, 200000, 800000]

methods = {
    "append": "out = []\nfor i in range(N):\n    out.append(i*i)",
    "comprehension": "out = [i*i for i in range(N)]",
    "map + lambda": "out = list(map(lambda i: i*i, range(N)))"
}

times = {name: [] for name in methods}
memory = {name: [] for name in methods}

rows = [
    "| N | Способ | Время, мс | Память, МиБ |",
    "|---|---|---|---|"
]

for N in sizes:
    for name, stmt in methods.items():
        t = min(timeit.repeat(
            stmt,
            globals={"N": N},
            number=1,
            repeat=5
        ))

        namespace = {"N": N}

        tracemalloc.start()

        try:
            exec(stmt, namespace)
            current, peak = tracemalloc.get_traced_memory()
        finally:
            tracemalloc.stop()

        out = namespace["out"]

        assert len(out) == N
        assert out[0] == 0
        assert out[-1] == (N-1)**2

        del out
        del namespace

        times[name].append(t * 1000)
        memory[name].append(peak / 1024**2)

        row = (
            f"| {N} | {name} | "
            f"{times[name][-1]:.6f} | "
            f"{memory[name][-1]:.6f} |"
        )

        print(row)
        rows.append(row)

fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(13, 5)
)

positions = list(range(len(sizes)))
width = 0.25

for i, name in enumerate(methods):
    ax1.plot(
        sizes, times[name],
        "o-", label=name
    )

    ax2.bar(
        [x + (i-1)*width for x in positions],
        memory[name],
        width=width,
        label=name
    )

ax1.set_title("Время создания списка")
ax1.set_xlabel("N")
ax1.set_ylabel("Время, мс")
ax1.grid(True, alpha=0.3)
ax1.legend()

ax2.set_title("Пиковая память")
ax2.set_xlabel("Размер списка")
ax2.set_ylabel("Память, МиБ")
ax2.set_xticks(positions)
ax2.set_xticklabels([f"N={N}" for N in sizes])
ax2.grid(True, axis="y", alpha=0.3)
ax2.legend()

fig.tight_layout()

fig.savefig(
    BASE / "hw2_squares.png",
    dpi=150,
    bbox_inches="tight"
)

plt.close(fig)

fastest = min(
    methods,
    key=lambda name: times[name][-1]
)

analysis = (
    "Пиковая память трёх способов близка, поскольку "
    "в результате создаются списки одинакового размера "
    "с одинаковыми целыми числами. "
    "List comprehension обычно быстрее обычного цикла "
    "благодаря специализированным операциям Python "
    "для построения списка. "
    "Цикл с append выполняет дополнительные операции "
    "вызова метода на каждой итерации. "
    "Map с lambda имеет накладные расходы на вызов "
    "функции для каждого элемента. "
    f"В данном эксперименте при N=800000 быстрее "
    f"всех оказался способ {fastest}. "
    "Генератор без последующего преобразования в список "
    "позволил бы снизить дополнительную память до O(1), "
    "поскольку элементы вычисляются по требованию."
)

print(analysis)

(BASE / "hw2_analysis.md").write_text(
    "# Анализ времени и памяти\n\n"
    + analysis + "\n",
    encoding="utf-8"
)

(BASE / "hw2_results.md").write_text(
    "# Результаты эксперимента\n\n"
    + "\n".join(rows)
    + "\n\n![Дашборд](hw2_squares.png)\n",
    encoding="utf-8"
)

print("SUCCESS: squares benchmark completed")
