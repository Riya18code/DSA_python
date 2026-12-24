
from collections import deque

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def create_tree():
    value = int(input("Enter node value (-1 for no node): "))

    if value == -1:
        return None

    root = Node(value)

    print("Enter left child of", value)
    root.left = create_tree()

    print("Enter right child of", value)
    root.right = create_tree()

    return root


def level_order(root):
    if root is None:
        return

    queue = deque([root])

    while queue:
        current = queue.popleft()
        print(current.data, end=" ")

        if current.left:
            queue.append(current.left)

        if current.right:
            queue.append(current.right)


root = create_tree()

print("Level Order Traversal:")
level_order(root)
print()
