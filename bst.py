from functools import cache


class Node[T]:
    def __init__(self, value: T) -> None:
        self.value = value
        self.left: Node[T] | None = None
        self.right: Node[T] | None = None


class BST[T]:
    def __init__(self) -> None:
        self.root: Node[T] | None = None
        self._height = 0

    @staticmethod
    @cache
    def _subtree_height(node: Node[T] | None) -> int:
        """Высота поддерева рекурсией с кешем (functools.cache)."""
        if node is None:
            return 0
        return 1 + max(BST._subtree_height(node.left), BST._subtree_height(node.right))

    def height_cached(self) -> int:
        """Высота дерева рекурсией с кешем.

        На вырожденном дереве глубже ~1000 уровней падает с RecursionError.
        """
        return BST._subtree_height(self.root)

    def insert(self, value: T) -> None:
        """Вставляет значение в дерево. Повторяющиеся значения игнорируются."""
        BST._subtree_height.cache_clear()
        if self.root is None:
            self.root = Node(value)
            self._height = 1
            return

        depth = 1                       # глубина текущего узла
        node = self.root
        while True:
            if value == node.value:
                return
            elif value < node.value:
                if node.left is None:
                    node.left = Node(value)
                    self._height = max(self._height, depth + 1)
                    return
                node = node.left
                depth += 1
            else:
                if node.right is None:
                    node.right = Node(value)
                    self._height = max(self._height, depth + 1)
                    return
                node = node.right
                depth += 1

    def height(self) -> int:
        """Высота дерева: число уровней. У пустого дерева 0."""
        return self._height

    def search(self, value: T) -> Node[T] | None:
        """Возвращает узел со значением value или None, если его нет."""
        node = self.root
        while node is not None:
            if node.value == value:
                return node
            elif value < node.value:
                node = node.left
            else:
                node = node.right
        return None

    def inorder(self) -> list[T]:
        """Значения дерева в порядке возрастания (симметричный обход).

        Рекурсивный: для проверок на небольших деревьях,
        на вырожденном дереве глубже ~1000 уровней падает с RecursionError.
        """
        result: list[T] = []

        def visit(node: Node[T] | None) -> None:
            if node is None:
                return
            visit(node.left)
            result.append(node.value)
            visit(node.right)

        visit(self.root)
        return result

