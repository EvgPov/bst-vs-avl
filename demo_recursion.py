import sys

from avl import AVL
from bst import BST

print("Предел рекурсии:", sys.getrecursionlimit())

for n in (500, 2000):
    tree = BST()
    for x in range(1, n + 1):          # по возрастанию: дерево-цепочка
        tree.insert(x)
    print(f"\nBST, n = {n}, высота (счётчик) = {tree.height()}")
    for name in ("inorder", "height_cached"):
        try:
            getattr(tree, name)()
            print(f"  {name}(): работает")
        except RecursionError:
            print(f"  {name}(): RecursionError")

avl = AVL()
for x in range(1, 100_001):
    avl.insert(x)
print(f"\nAVL, n = 100000, высота = {avl.height()}, inorder вернул {len(avl.inorder())} значений")
