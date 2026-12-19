import random
import string
from pathlib import Path

DEFAULT_SEED = 42


def ascending(n: int) -> list[int]:
    return list(range(1, n + 1))


def descending(n: int) -> list[int]:
    return list(range(n, 0, -1))


def zigzag(n: int) -> list[int]:
    low = 1
    high = n
    result = []
    while low <= high:
        result.append(low)
        if low != high:
            result.append(high)
        low += 1
        high -= 1
    return result


def random_order(n: int, seed: int = DEFAULT_SEED) -> list[int]:
    rng = random.Random(seed)
    values = ascending(n)
    rng.shuffle(values)
    return values


def random_words(n: int, seed: int = DEFAULT_SEED, length: int = 6) -> list[str]:
    letters = string.ascii_lowercase
    max_words = len(letters) ** length
    if n > max_words:
        raise ValueError(
            f"Нельзя получить {n} разных слов длины {length}: "
            f"всего существует {max_words}"
        )
    words: list[str] = []
    seen: set[str] = set()

    rng = random.Random(seed)
    while len(words) < n:
        word = "".join(rng.choices(letters, k=length))
        if word not in seen:
            seen.add(word)
            words.append(word)
    return words


def save_values(values: list[int] | list[str], path: Path) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for value in values:
            f.write(f"{value}\n")


def load_numbers(path: Path) -> list[int]:
    numbers: list[int] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            numbers.append(int(line))
    return numbers


def load_words(path: Path) -> list[str]:
    words: list[str] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            word = line.strip()
            if not word:
                continue
            words.append(word)
    return words
