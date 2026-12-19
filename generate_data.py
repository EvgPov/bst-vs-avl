from pathlib import Path

import datasets

DATA_DIR = Path(__file__).parent / "data"
SIZES = [1000, 2000, 5000, 10000]

GENERATORS = {
    "ascending": datasets.ascending,
    "descending": datasets.descending,
    "zigzag": datasets.zigzag,
    "random_order": datasets.random_order,
    "random_words": datasets.random_words,
}


if __name__ == "__main__":
    DATA_DIR.mkdir(exist_ok=True)
    for func_name, func in GENERATORS.items():
        for size in SIZES:
            file_name = f"{func_name}_{size}.txt"
            data = func(size)
            datasets.save_values(data, DATA_DIR / file_name)
            print(f"Создан {file_name}: {len(data)} значений")
