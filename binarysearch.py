
n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    value = int(input(f"Enter element {i+1}: "))
    arr.append(value)

arr.sort()

print("Sorted array:", arr)

target = int(input("Enter element to search: "))

low = 0
high = n - 1

found = False

while low <= high:
    mid = (low + high) // 2

    if arr[mid] == target:
        print("Element found at index:", mid)
        found = True
        break

    elif target > arr[mid]:
        low = mid + 1

    else:
        high = mid - 1

if not found:
    print("Element not found")
