def quick_sort(array):
    if len(array) <= 1:
        return array
    else:
        greater =[i for i in array[1:] if i > array[0]]
        less =[i for i in array[1:] if i <= array[0]]
        return quick_sort(greater) + [array[0]] + quick_sort(less)