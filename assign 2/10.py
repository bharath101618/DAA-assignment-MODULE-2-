def multiply(a, b):
    if a < 10 or b < 10:
        return a * b

    n = max(len(str(a)), len(str(b)))
    m = n // 2

    a1 = a // 10**m
    a0 = a % 10**m
    b1 = b // 10**m
    b0 = b % 10**m

    c0 = multiply(a0, b0)
    c2 = multiply(a1, b1)
    c1 = multiply(a0 + a1, b0 + b1) - (c0 + c2)

    c = c2 * 10**(2*m) + c1 * 10**m + c0

    return c

a = 1234
b = 5678
result = multiply(a, b)
print("Result:", result)
