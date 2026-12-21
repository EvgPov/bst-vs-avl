from pathlib import Path
import time
import csv
import random
from bst import BST
from avl import AVL
from datasets import load_words, load_numbers, DEFAULT_SEED
from generate_data import DATA_DIR

RESULTS_DIR = Path(__file__).parent / "results"
SEARCH_COUNT = 1000                     # сколько значений ищем,
SEARCH_REPEATS = 5                      # сколько раз повторяем весь замер.


def measure_search(tree: BST | AVL, targets: list) -> float:
    times = []
    for _ in range(SEARCH_REPEATS):
        start = time.perf_counter()
        for value in targets:
            tree.search(value)
        stop = time.perf_counter()
        times.append(stop - start)
    return min(times) / len(targets)


def run_one(path: Path) -> dict:
    data_type, size = path.stem.rsplit("_", 1)
    result = {
        "type": data_type,
        "size": int(size),
        "bst_height": 0,
        "avl_height": 0,
        "bst_time": 0.0,
        "avl_time": 0.0,
        "bst_search_time": 0.0,
        "avl_search_time": 0.0,
    }

    values = load_words(path) if data_type == "random_words" else load_numbers(path)

    bst_tree = BST()
    avl_tree = AVL()

    start = time.perf_counter()                             # время до построения
    for value in values:
        bst_tree.insert(value)
    stop = time.perf_counter()                              # время после построения
    result["bst_time"] = round(stop - start, 6)             # время построения дерева BST

    result["bst_height"] = bst_tree.height()

    start = time.perf_counter()                             # время до построения
    for value in values:
        avl_tree.insert(value)
    stop = time.perf_counter()                              # время после построения
    result["avl_time"] = round(stop - start, 6)             # время построения дерева AVL
    result["avl_height"] = avl_tree.height()

    # одни и те же случайные значения ищем в обоих деревьях
    targets = random.Random(DEFAULT_SEED).sample(values, SEARCH_COUNT)
    result["bst_search_time"] = round(measure_search(bst_tree, targets), 9)
    result["avl_search_time"] = round(measure_search(avl_tree, targets), 9)

    return result


def main():
    trees_results: list[dict] = []

    RESULTS_DIR.mkdir(exist_ok=True)

    for path in sorted(DATA_DIR.glob("*.txt")):
        print(path.name)
        trees_results.append(run_one(path))

    trees_results.sort(key=lambda r: (r["type"], r["size"]))

    with open(RESULTS_DIR/"results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=trees_results[0].keys())
        writer.writeheader()
        writer.writerows(trees_results)

    print(f"Результаты сохранены в {RESULTS_DIR / 'results.csv'}")


if __name__ == "__main__":
    main()
