def gcd(a, b):
    while b != 0:
        temp = a % b
        a = b
        b = temp
    return a

def gcd_of_three(a, b, c):
    x = gcd(a, b)
    return gcd(x, c)

a = 24
b = 36
c = 60

result = gcd_of_three(a, b, c)

if result == 0:
    print("Invalid")
else:
    print("GCD:", result)