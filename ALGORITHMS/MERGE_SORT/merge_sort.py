def merge_sort(a):
    if len(a) <= 1:
        return a
    
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])

    return merge(left,right)

def merge(left, right):
    res = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            res.append(left[i])
            i += 1

        else:
            res.append(right[j])
            j += 1

    if i >= len(left):
        while j < len(right):
            res.append(right[j])
            j += 1

    if j >= len(right):
        while i < len(left):
            res.append(left[i])
            i += 1

    return res



a = [38, 27, 43, 3, 9, 82, 10]
sorted_array = merge_sort(a)
print("Original array:", a)
print("Sorted array:", sorted_array)    