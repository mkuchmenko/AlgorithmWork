def selection_sort(arr: list):
    for i in range(len(arr)):
        max_idx=i
        for j in range(i+1,len(arr)):
            if arr[j] > arr[max_idx]:
                max_idx=j
        arr[i], arr[max_idx]=arr[max_idx], arr[i]
    return arr

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j] < arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j=i-1
        while j>=0 and key > arr[j]:
            arr[j+1]= arr[j]
            j-=1
        arr[j+1]= key
    return arr

def quick_sort(array):
    if len(array) <= 1:
        return array
    else:
        greater =[i for i in array[1:] if i > array[0]]
        less =[i for i in array[1:] if i <= array[0]]
        return quick_sort(greater) + [array[0]] + quick_sort(less)