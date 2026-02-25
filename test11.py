#Find Factorial of n numbers using recursive function.
def fact(n):
    if n == 0:
        return 1
    else:
        return n * fact(n-1)
n = int(input("Enter a number: "))
for i in range(1,n):
    print("Factorial of", i, "is", fact(i))
result = fact(n)
