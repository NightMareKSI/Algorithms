def selection_sort(a):
    n = len(a)
    for i in range(n-1):
        min = i
        for j in range(i+1, n):
            if a[j] < a[min]:
                min = j
        if (min != i):
            a[i], a[min] = a[min], a[i]
    return a

a = [38, 27, 43, 3, 9, 82, 10]
print("Original array:", a)
sorted_array = selection_sort(a)
print("Sorted array:", sorted_array)