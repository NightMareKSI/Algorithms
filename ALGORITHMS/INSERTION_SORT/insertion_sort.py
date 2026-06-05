def insertion_sort(a):
    n = len(a)
    for i in range(1, n):
        temp = a[i]
        j = i-1
        while j >= 0 and a[j] > temp:
            a[j+1] = a[j]
            j -= 1
        
        a[j+1] = temp
    
    return a

a = [38, 27, 43, 3, 9, 82, 10]
print("Original array:", a)
sorted_array = insertion_sort(a)
print("Sorted array:", sorted_array)