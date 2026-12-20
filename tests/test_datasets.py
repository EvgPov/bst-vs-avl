import string

import pytest
from datasets import (ascending, descending, zigzag,
                     random_order, random_words,
                     save_values, load_numbers, load_words)


@pytest.mark.parametrize("n, expected", [
    (0, []),
    (1, [1]),
    (5, [1, 2, 3, 4, 5]),
    (6, [1, 2, 3, 4, 5, 6]),
])
def test_ascending(n, expected):
    assert ascending(n) == expected


@pytest.mark.parametrize("n, expected", [
    (0, []),
    (1, [1]),
    (5, [5, 4, 3, 2, 1]),
    (9, [9, 8, 7, 6, 5, 4, 3, 2, 1]),
])
def test_descending(n, expected):
    assert descending(n) == expected


@pytest.mark.parametrize("n, expected", [
    (0, []),
    (1, [1]),
    (5, [1, 5, 2, 4, 3]),
    (6, [1, 6, 2, 5, 3, 4]),
])
def test_zigzag(n, expected):
    assert zigzag(n) == expected


@pytest.mark.parametrize("n", list(range(50)))
def test_zigzag_contains_all_numbers(n):
    assert sorted(zigzag(n)) == ascending(n)


@pytest.mark.parametrize("n, seed", [
    (10, 1),
    (100, 1),
    (1000, 7)
])
def test_random_order_same_seed(n, seed):
    assert random_order(n, seed=seed) == random_order(n, seed=seed)


def test_random_order_different_seed():
    assert random_order(100, seed=1) != random_order(100, seed=2)


@pytest.mark.parametrize("n", [0, 1, 10, 1000])
def test_random_order_contains_all_numbers(n: int):
    assert sorted(random_order(n)) == ascending(n)


@pytest.mark.parametrize("n", [0, 1, 100, 1000])
def test_random_words_length_n(n: int):
    assert len(random_words(n)) == n


@pytest.mark.parametrize("n", [10, 100, 1000, 10000])
def test_random_words_different_words(n: int):
    assert len(set(random_words(n))) == n


@pytest.mark.parametrize("length", [2, 6, 10, 100])
def test_random_words_length_of_english_word(length: int):
    words = random_words(10, length=length)
    for word in words:
        assert len(word) == length
        assert set(word) <= set(string.ascii_lowercase)


@pytest.mark.parametrize("n, seed", [
    (10, 1),
    (100, 1),
    (1000, 7)
])
def test_random_words_same_seed(n: int, seed: int):
    assert random_words(n, seed=seed) == random_words(n, seed=seed)


def test_random_words_too_many():
    with pytest.raises(ValueError):
        random_words(27, length=1)


def test_save_and_load_numbers(tmp_path):
    path = tmp_path / "numbers.txt"
    values = [3, 1, 2]
    save_values(values, path)
    assert load_numbers(path) == values


def test_save_and_load_words(tmp_path):
    path = tmp_path / "words.txt"
    values = ["one", "two", "three"]
    save_values(values, path)
    assert load_words(path) == values


def test_load_numbers_skip_empty_lines(tmp_path):
    path = tmp_path / "numbers.txt"
    path.write_text("1\n\n2\n",encoding="utf-8")
    assert load_numbers(path) == [1, 2]


def test_load_words_skips_empty_lines(tmp_path):
    path = tmp_path / "words.txt"
    path.write_text("one\n\ntwo\n", encoding="utf-8")
    assert load_words(path) == ["one", "two"]
