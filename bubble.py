def bubble_sort(arr):
    n = len(arr)
    for i in range(n-1, 0, -1):
        for cur in range(0, end):
            if arr[cur] > arr[cur+1]:
                arr[cur], arr[cur+1] = arr[cur+1], arr[cur]
    return arr

data = [5, 3, 8, 1, 4]
sorted_data = bubble_sort(data)
print("Sorted array", sorted_data)
