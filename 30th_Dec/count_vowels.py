def count_vowels(string):
    count = 0

    for ch in string:
        if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u' or ch == 'A' or ch == 'E' or ch == 'I' or ch == 'O' or ch == 'U':
            count += 1

    return count


string = "Hello World"
print("Total vowels:", count_vowels(string))