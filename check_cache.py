import sys

from bst import BST

sys.setrecursionlimit(1_000_000)
for n in (1000, 5000, 10000, 50000):
    tree = BST()
    for x in range(1, n + 1):
        tree.insert(x)
    try:
        tree.height_cached()
        print(n, "работает")
    except RecursionError:
        print(n, "RecursionError")
