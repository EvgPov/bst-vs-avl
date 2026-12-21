import pytest
import math
from avl import AVL, AVLNode, node_height, rotate_right, rotate_left, update_height
from datasets import ascending, descending, zigzag, random_order, random_words


def build(values: list) -> AVL:
    tree = AVL()
    for value in values:
        tree.insert(value)
    return tree


def check_avl(node: AVLNode | None) -> int:
    """Проверяет баланс и высоту каждого узла. Возвращает настоящую высоту поддерева."""
    if node is None:
        return 0
    left = check_avl(node.left)
    right = check_avl(node.right)
    assert abs(left - right) <= 1
    assert node.height == 1 + max(left, right)
    return 1 + max(left, right)


def test_empty_tree():
    tree = AVL()
    assert tree.height() == 0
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


@pytest.mark.parametrize("values", [
    [3, 2, 1],
    [1, 2, 3],
    [3, 1, 2],
    [1, 3, 2],
])
def test_rotation_cases(values: list[int]):
    tree = build(values)
    assert tree.root.value == 2
    assert tree.root.left.value == 1
    assert tree.root.right.value == 3


def test_example():
    tree = build([40, 20, 50, 10, 30, 5])
    assert tree.root.value == 20
    assert tree.root.right.left.value == 30


@pytest.mark.parametrize("generator", [ascending, descending, zigzag, random_order])
@pytest.mark.parametrize("n", [1, 10, 100, 1000])
def test_avl_is_balanced(generator, n: int):
    tree = build(generator(n))
    check_avl(tree.root)


@pytest.mark.parametrize("generator", [ascending, descending, zigzag])
@pytest.mark.parametrize("n", [10, 1000, 10000])
def test_avl_height_is_logarithmic(generator, n: int):
    assert build(generator(n)).height() <= 1.44 * math.log2(n + 2)


def test_rotate_right_moves_subtree():
    y = AVLNode(3)
    x = AVLNode(1)
    b = AVLNode(2)
    y.left = x
    x.right = b
    update_height(b)
    update_height(x)
    update_height(y)

    root = rotate_right(y)

    assert root is x          # x стал корнем
    assert x.right is y       # y ушёл вправо от x
    assert y.left is b        # B переехало к y левым потомком
    assert y.height == 2
    assert x.height == 3


def test_rotate_left_moves_subtree():
    x = AVLNode(1)
    y = AVLNode(3)
    b = AVLNode(2)
    x.right = y
    y.left = b
    update_height(b)
    update_height(y)
    update_height(x)

    root = rotate_left(x)

    assert root is y          # y стал корнем
    assert y.left is x        # x ушёл влево от y
    assert x.right is b       # B переехало к x правым потомком
    assert x.height == 2
    assert y.height == 3


def test_node_height_none():
    assert node_height(None) == 0               # пустое поддерево
    assert node_height(AVLNode(5)) == 1         # лист
