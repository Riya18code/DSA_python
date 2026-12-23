
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def insert(root, value):
    if root is None:
        return Node(value)

    if value < root.data:
        root.left = insert(root.left, value)
    elif value > root.data:
        root.right = insert(root.right, value)

    return root


def search(root, key):
    if root is None:
        return False

    if root.data == key:
        return True

    if key < root.data:
        return search(root.left, key)

    return search(root.right, key)


root = None

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input(f"Enter value {i + 1}: "))
    root = insert(root, value)

key = int(input("Enter value to search: "))

if search(root, key):
    print("Element found in BST")
else:
    print("Element not found in BST")
