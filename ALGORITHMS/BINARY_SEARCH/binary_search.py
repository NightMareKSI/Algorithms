def binary_search(a, target):
    left = 0
    right = len(a)- 1

    while left <= right:
        mid = (left + right) // 2
        if a[mid] == target:
            return mid
        elif a[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

a = [3, 9, 10, 27, 38, 43, 82]
target1 = 10
target2 = 5

index1 = binary_search(a, target1)
index2 = binary_search(a, target2)

if index1 != -1:
    print(f"Element found at index:", index1)
else:
    print("Element not found in the array.")

if index2 != -1:
    print(f"Element found at index:", index2)
else:
    print("Element not found in the array.")