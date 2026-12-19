class Node:
    def __init__(self, value: int) -> None:
        self.value = value
        self.left: Node | None = None
        self.right: Node | None= None

class BST:
    def __init__(self) -> None:
        self.root: Node | None = None


    def insert(self, value: int) -> None:
        """Вставляет значение в дерево. Повторяющиеся значения игнорируются."""
        if self.root is None:
            self.root = Node(value)
            return

        node = self.root
        while True:
            if value == node.value:
                return
            elif value < node.value:
                if node.left is None:
                    node.left = Node(value)
                    return
                node = node.left
            else:
                if node.right is None:
                    node.right = Node(value)
                    return
                node = node.right



    def search(self, value: int) -> Node | None:
        node = self.root
        while node is not None:
            if node.value == value:
                return node
            elif value < node.value:
                node = node.left
            else:
                node = node.right
        return None


tree = BST()
for i in [5, 3, 8, 1, 4, 6]:
    tree.insert(i)

print(tree.root.value)
print(tree.root.left.value)
print(tree.root.right.left.value)
print(tree.search(4) is not None)
print(tree.search(7) is not None)
