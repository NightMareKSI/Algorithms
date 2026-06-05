def bubble_sort(a):
    n = len(a)
    for i in range(n-1):
        flag = 0
        for j in range(n-1-i):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
                flag = 1

        if flag == 0:
            break
    
    return a

a = [38, 27, 43, 3, 9, 82, 10]
print("Original array:", a)
sorted_array = bubble_sort(a)
print("Sorted array:", sorted_array)