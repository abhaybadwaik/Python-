def primeNumber(x):
    if x <=1:
        return "Not a Prime Number"
    else:
        for i in range(2,x):
            if x % i == 0:
                return "Not a Prime Number"
        return "Prime Number"
print(primeNumber(5))

print(primeNumber(5))   # Prime Number
print(primeNumber(11))  # Prime Number
print(primeNumber(27))  # Not a Prime Number
print(primeNumber(9))   # Not a Prime Number
print(primeNumber(50))  # Not a Prime Number
