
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


def find_min(root):
    while root.left:
        root = root.left

    return root


def delete(root, key):
    if root is None:
        return None

    if key < root.data:
        root.left = delete(root.left, key)

    elif key > root.data:
        root.right = delete(root.right, key)

    else:
        if root.left is None:
            return root.right

        if root.right is None:
            return root.left

        successor = find_min(root.right)
        root.data = successor.data
        root.right = delete(root.right, successor.data)

    return root


def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


root = None

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input(f"Enter value {i + 1}: "))
    root = insert(root, value)

print("Original BST:")
inorder(root)

key = int(input("\nEnter value to delete: "))

root = delete(root, key)

print("BST after deletion:")
inorder(root)
print()
