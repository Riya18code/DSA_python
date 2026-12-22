
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def create_tree():
    value = int(input("Enter node value (-1 for no node): "))

    if value == -1:
        return None

    new_node = Node(value)

    print("Enter left child of", value)
    new_node.left = create_tree()

    print("Enter right child of", value)
    new_node.right = create_tree()

    return new_node


def display_tree(root):
    if root is None:
        return

    print(root.data, end=" ")
    display_tree(root.left)
    display_tree(root.right)


print("Create Binary Tree")
root = create_tree()

print("Binary Tree (Preorder):")
display_tree(root)
print()
