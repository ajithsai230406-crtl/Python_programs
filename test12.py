#To find Fibonacci of n numbers using recursive function.
def fibo(n):
    if n <= 1:
        return n
    else:
        return fibo(n-1) + fibo(n-2)
num = int(input("Enter a number : "))
print("Fibonacci series is:")
for i in range(num):
    print(fibo(i),end=",")