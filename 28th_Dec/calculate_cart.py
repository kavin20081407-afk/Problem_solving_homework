def calculate_cart(n):
    total = 0

    for i in range(n):
        item, quantity = cart[i].split()
        quantity = int(quantity)

        if item == 'M':
            price = 500
        elif item == 'J':
            price = 3000
        elif item == 'T':
            price = 1500
        elif item == 'P':
            price = 10

        total = total + (price * quantity)
    return total


n = 3
cart = ["M 3", "J 1", "T 2"]

print(calculate_cart(n), "INR")