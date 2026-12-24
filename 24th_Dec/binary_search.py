def binary_search(arr, target):
    n = 0
    for _ in arr:          
        n += 1
    low = 0
    high = n - 1
    comparisons = 0
    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        if arr[mid] == target:
            return mid, comparisons
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, comparisons

arr = [3, 8, 12, 17, 23, 31, 45, 56, 72]
index, count = binary_search(arr, 56)
print("Found at index:", index)
print("Comparisons:", count)