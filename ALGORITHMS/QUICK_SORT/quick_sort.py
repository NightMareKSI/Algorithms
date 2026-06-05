def quick_sort(a, lb, ub):
    if lb < ub:
        pivot_index = partition(a, lb, ub)
        quick_sort(a, lb, pivot_index - 1)
        quick_sort(a, pivot_index + 1, ub)

def partition(a, lb, ub):
    pivot = a[lb]
    start = lb
    end = ub

    while start < end:
        while a[start] <= pivot and start < end:
            start += 1
        while a[end] > pivot:
            end -= 1
        if start < end:
            a[start], a[end] = a[end], a[start]

    a[lb], a[end] = a[end], a[lb]
    return end

a = [38, 27, 43, 3, 9, 82, 10]
print("Original array:", a)
quick_sort(a, 0, len(a) - 1)
print("Sorted array:", a)    