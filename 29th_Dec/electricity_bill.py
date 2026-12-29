def calculate_bill(arr):
    first = arr[0]
    next = arr[1]
    remaining = arr[2]

    first = first * 8
    next = next * 12
    remaining = remaining * 15

    usage = arr[0] + arr[1] + arr[2]
    total = first + next + remaining

    print("Total bill :", total)
    print("Total Usage :", usage)


arr = [100, 200, 50]

calculate_bill(arr)