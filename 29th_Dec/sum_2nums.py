def sum_between(arr, a, b):
    total = 0

    for num in arr:
        if num > a and num < b:
            total += num

    return total


arr = [4, 1, 4, 8, 2, 4, 10, 1]
a = 3
b = 7

print(sum_between(arr, a, b))