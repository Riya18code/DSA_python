
import heapq

priority_queue = []

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input(f"Enter element {i + 1}: "))
    heapq.heappush(priority_queue, value)

print("Priority Queue:", priority_queue)

print("Elements removed according to priority:")

while priority_queue:
    print(heapq.heappop(priority_queue))
