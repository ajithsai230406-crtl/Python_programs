#To Determine the given input is an amstrong number or not.
n = int(input("Enter any number : "))
sum = 0
temp = n
while temp > 0:
    digit = temp%10
    sum += digit ** 3
    temp //= 10
if sum == n:
    print(f"The given number {n} is an Amstrong number")
else:
    print(f"The given number {n} is not an Amstrong number")

