
import timeit
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parent

sizes = [100, 1000, 10000, 100000]
results = {"list": [], "set": [], "dict": []}

lines = [
    "# Задача 1. Поиск элемента",
    "",
    "| n | list, мкс | set, мкс | dict, мкс | Ускорение set | Ускорение dict |",
    "|---|---|---|---|---|---|"
]

for n in sizes:
    collections = {
        "list": list(range(n)),
        "set": set(range(n)),
        "dict": {i: i for i in range(n)}
    }

    for name, data in collections.items():
        assert -1 not in data

        t = min(timeit.repeat(
            "target in data",
            globals={"target": -1, "data": data},
            number=1000,
            repeat=5
        ))

        results[name].append(t / 1000 * 1e6)

    a, b, c = [
        results[name][-1]
        for name in ["list", "set", "dict"]
    ]

    row = (
        f"| {n} | {a:.6f} | {b:.6f} | "
        f"{c:.6f} | {a/b:.2f} | {a/c:.2f} |"
    )

    print(row)
    lines.append(row)

fig, ax = plt.subplots(figsize=(9, 5))

for name, times in results.items():
    ax.plot(sizes, times, "o-", label=name)

ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("Размер коллекции n")
ax.set_ylabel("Время одной проверки, мкс")
ax.set_title("Поиск отсутствующего элемента")
ax.grid(True, which="both", alpha=0.2)
ax.legend()

fig.savefig(
    BASE / "hw1_search.png",
    dpi=150,
    bbox_inches="tight"
)

plt.close(fig)

conclusion = (
    "Поиск отсутствующего элемента в list имеет "
    "сложность O(n), поскольку проверяются все элементы. "
    "Поиск в set и dict в среднем имеет сложность O(1), "
    "так как используются хеш-таблицы. "
    "Разница между set и dict зависит от реализации "
    "и условий измерения. При поиске первого элемента "
    "списка время также будет O(1)."
)

print(conclusion)

lines.extend([
    "",
    "![График поиска](hw1_search.png)",
    "",
    "## Вывод",
    "",
    conclusion
])

(BASE / "hw1_analysis.md").write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8"
)

print("SUCCESS: search benchmark completed")
