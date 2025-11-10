'''def printNum(x):
    if x == 0:
        return
    print(x)
    printNum(x-1)
printNum(8)'''

#factorial program in function
'''def factorial(n):
    if n == 0:
        return 1
    return n * factorial (n-1)
print(factorial(5))'''

#SUM OF NATURAL NUMBER
def SumNatural(n):
    if n == 1:
        return 1
    return n + SumNatural(n-1)
print(SumNatural(10))