def pass_marks(arr):
    result = []

    for mark in arr:
        if mark >= 40:
            result.append(mark)

    return result


arr = [25, 65, 80, 35, 90, 40]

print(pass_marks(arr))