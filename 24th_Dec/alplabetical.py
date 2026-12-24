def first_alphabetically(words):
    first = words[0]
    for word in words:
        if word < first:
            first = word

    return first

words = ["banana", "apple", "cherry", "mango", "grapes"]
result = first_alphabetically(words)
print("First alphabetically:", result)