def second_max(arr):
    maximum = arr[0]
    second = arr[1]

    if second > maximum:
        maximum = second
        second = maximum

    for i in range(2, len(arr)):
        if arr[i] > maximum:
            second = maximum
            maximum = arr[i]
        elif arr[i] > second:
            second = arr[i]

    return second


arr = [10, 50, 30, 80, 20, 60]

print("Second Maximum :", second_max(arr))