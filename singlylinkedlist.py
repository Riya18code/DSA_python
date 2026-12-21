
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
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

    def display(self):
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


linked_list = LinkedList()

n = int(input("Enter number of nodes: "))

for i in range(n):
    value = int(input(f"Enter value for node {i + 1}: "))
    linked_list.insert(value)

print("Singly Linked List:")
linked_list.display()
