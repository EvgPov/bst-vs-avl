import csv
from pathlib import Path

from matplotlib.ticker import LogFormatter
import matplotlib.pyplot as plt

from experiment import RESULTS_DIR

TYPE_NAMES = {
    "ascending": "отсортировано по возрастанию (числа)",
    "descending": "отсортировано по убыванию (числа)",
    "random_order": "случайный порядок (числа)",
    "random_words": "случайный порядок (слова)",
    "zigzag": "зигзаг (числа)"
}


def load_results(path: Path) -> list[dict]:
    results = []
    with open(path, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            results.append({
                "type": row["type"],
                "size": int(row["size"]),
                "bst_height": int(row["bst_height"]),
                "avl_height": int(row["avl_height"]),
                "bst_time": float(row["bst_time"]),
                "avl_time": float(row["avl_time"]),
                "bst_search_time": float(row["bst_search_time"]),
                "avl_search_time": float(row["avl_search_time"]),
            })
    return results


def plot_type(rows: list[dict], data_type: str) -> Path:
    rows_type = [row for row in rows if row["type"] == data_type]
    sizes = [row["size"] for row in rows_type]
    bst_heights = [row["bst_height"] for row in rows_type]
    avl_heights = [row["avl_height"] for row in rows_type]
    bst_times = [row["bst_time"] * 1000 for row in rows_type]
    avl_times = [row["avl_time"] * 1000 for row in rows_type]
    bst_search_times = [row["bst_search_time"] * 100 * 1_000_000 for row in rows_type]
    avl_search_times = [row["avl_search_time"] * 100 * 1_000_000 for row in rows_type]

    path = RESULTS_DIR / f"{data_type}.png"

    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 4))   # 1 строка, 3 графика

    for ax in (ax1, ax2, ax3):
        ax.set_yscale("log")
        ax.yaxis.set_major_formatter(LogFormatter())
        ax.yaxis.set_minor_formatter(LogFormatter(labelOnlyBase=False))

    ax1.plot(sizes, bst_heights, marker="o", label="BST")
    ax1.plot(sizes, avl_heights, marker="o", label="AVL")
    ax1.set_xlabel("Размер массива данных")
    ax1.set_ylabel("Высота дерева")
    ax1.legend()                                # подписи линий из label

    ax2.plot(sizes, bst_times, marker="o", label="BST")
    ax2.plot(sizes, avl_times, marker="o", label="AVL")
    ax2.set_xlabel("Размер массива данных")
    ax2.set_ylabel("Время построения дерева, мс")
    ax2.legend()

    ax3.plot(sizes, bst_search_times, marker="o", label="BST")
    ax3.plot(sizes, avl_search_times, marker="o", label="AVL")
    ax3.set_xlabel("Размер массива данных")
    ax3.set_ylabel("Время 100 поисков, мкс")
    ax3.legend()

    fig.suptitle(
        "Зависимость высоты деревьев, времени построения и времени поиска от размера\n"
        f"данные: {TYPE_NAMES[data_type]}"
    )
    fig.tight_layout()                          # чтобы подписи не налезали друг на друга
    fig.savefig(path)
    plt.close(fig)                              # освободить память; важно, если рисуете в цикле
    return path


def main():
    results_path = RESULTS_DIR / "results.csv"
    results: list[dict] = load_results(results_path)
    print(f"Данные загружены из {results_path}: {len(results)} записей")
    data_types: list[str] = sorted({row["type"] for row in results})
    for data_type in data_types:
        path = plot_type(results, data_type)
        print(f"Построен график по данным типа '{TYPE_NAMES[data_type]}' и сохранен в файле {path}")


if __name__ == "__main__":
    main()


