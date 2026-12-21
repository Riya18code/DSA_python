
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node
        new_node.prev = current

    def display_forward(self):
        current = self.head

        while current:
            print(current.data, end=" <-> ")
            current = current.next

        print("None")

    def display_backward(self):
        current = self.head

        if current is None:
            print("List is empty")
            return

        while current.next:
            current = current.next

        while current:
            print(current.data, end=" <-> ")
            current = current.prev

        print("None")


dll = DoublyLinkedList()

n = int(input("Enter number of nodes: "))

for i in range(n):
    value = int(input(f"Enter value {i + 1}: "))
    dll.insert(value)

print("Forward Traversal:")
dll.display_forward()

print("Backward Traversal:")
dll.display_backward()
