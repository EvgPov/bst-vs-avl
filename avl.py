class AVLNode[T]:
    def __init__(self, value: T) -> None:
        self.value = value
        self.left: AVLNode[T] | None = None
        self.right: AVLNode[T] | None = None
        self.height = 1


def node_height(node: AVLNode | None) -> int:
    """Высота поддерева: 0 для пустого, иначе сохранённая в узле."""
    if node is None:
        return 0
    return node.height


def update_height(node: AVLNode) -> None:
    """Пересчитывает высоту узла по высотам потомков."""
    node.height = 1 + max(node_height(node.left), node_height(node.right))


def balance(node: AVLNode) -> int:
    """Баланс узла: высота левого минус высота правого."""
    return node_height(node.left) - node_height(node.right)


def rotate_right(y: AVLNode) -> AVLNode:
    """Правый поворот вокруг y. Возвращает новый корень поддерева."""
    x = y.left
    y.left = x.right
    x.right = y
    update_height(y)
    update_height(x)
    return x


def rotate_left(x: AVLNode) -> AVLNode:
    """Левый поворот вокруг x. Возвращает новый корень поддерева."""
    y = x.right
    x.right = y.left
    y.left = x
    update_height(x)
    update_height(y)
    return y


def rebalance(node: AVLNode) -> AVLNode:
    """Восстанавливает баланс узла поворотами. Возвращает корень поддерева."""
    update_height(node)
    b = balance(node)

    if b > 1:                                   # перевес слева
        if balance(node.left) < 0:              # зигзаг
            node.left = rotate_left(node.left)
        return rotate_right(node)

    if b < -1:                                  # перевес справа
        if balance(node.right) > 0:             # зигзаг
            node.right = rotate_right(node.right)
        return rotate_left(node)
    return node                  # баланс в порядке, поворот не нужен


def _insert[T](node: AVLNode[T] | None, value: T) -> AVLNode[T]:
    """Вставляет value в поддерево node. Возвращает новый корень поддерева."""
    if node is None:
        return AVLNode(value)  # нашли место — новый лист
    if value < node.value:
        node.left = _insert(node.left, value)
    elif value > node.value:
        node.right = _insert(node.right, value)
    else:
        return node  # повтор — ничего не меняем
    return rebalance(node)  # на обратном пути — проверка баланса


class AVL[T]:
    def __init__(self) -> None:
        self.root: AVLNode[T] | None = None

    def insert(self, value: T) -> None:
        """Вставляет значение, сохраняя баланс. Повторы игнорируются."""
        self.root = _insert(self.root, value)

    def height(self) -> int:
        """Высота дерева: число уровней. У пустого дерева 0."""
        return node_height(self.root)

    def search(self, value: T) -> AVLNode[T] | None:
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

        Рекурсивный: глубина рекурсии равна высоте дерева, у AVL это O(log n).
        """
        result: list[T] = []

        def visit(node: AVLNode[T] | None) -> None:
            if node is None:
                return
            visit(node.left)
            result.append(node.value)
            visit(node.right)

        visit(self.root)
        return result

