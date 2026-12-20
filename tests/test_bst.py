import pytest
from bst import BST
from datasets import ascending, descending, zigzag, random_order, random_words


def build(values: list) -> BST:
    tree = BST()
    for value in values:
        tree.insert(value)
    return tree


def test_empty_tree():
    tree = BST()
    assert tree.height() == 0
    assert tree.height_cached() == 0
    assert tree.inorder() == []
    assert tree.search(5) is None


def test_inorder_for_numbers():
    assert build([5, 3, 8, 1, 4]).inorder() == [1, 3, 4, 5, 8]


def test_inorder_with_repeats():
    assert build([5, 3, 5, 3, 4]).inorder() == [3, 4, 5]


@pytest.mark.parametrize("n", [1, 10, 500, 1000])
def test_inordered_for_random_order(n: int):
    assert build(random_order(n)).inorder() == sorted(random_order(n))


@pytest.mark.parametrize("n", [1, 10, 500, 1000])
def test_inordered_for_random_words(n: int):
    assert build(random_words(n)).inorder() == sorted(random_words(n))


def test_search_is_true():
    values = [5, 3, 8, 1, 4]
    tree = build(values)
    for v in values:
        assert tree.search(v).value == v


def test_search_is_false():
    assert build([3, 5, 7, 9, 1]).search(2) is None


@pytest.mark.parametrize("values, expected", [
    ([5, 3, 8, 1, 4], 3),
    ([5, 5, 5], 1)
])
def test_real_tree_height(values: list[int], expected):
    assert build(values).height() == expected


@pytest.mark.parametrize("generator", [ascending, descending, zigzag])
@pytest.mark.parametrize("n", [1, 10, 500])
def test_degenerate_tree_height(generator, n: int):
    assert build(generator(n)).height() == n


@pytest.mark.parametrize("values", [
    [5, 3, 8, 1, 4],
    [5, 5, 5]
])
def test_height_cached_is_height(values: list[int]):
    assert build(values).height_cached() == build(values).height()


def test_cached_clear():
    tree = build([3, 5, 7, 9, 1])
    height_cached_before = tree.height_cached()
    tree.insert(8)
    height_cached_after = tree.height_cached()
    assert height_cached_after > height_cached_before
    assert height_cached_after == tree.height() == 5
