#TO print reverse of a number.
n = int(input("Enter any number : "))
rev = 0
temp = n
while temp>0:
    num = temp%10
    rev = rev * 10 + num
    temp //= 10
print(f"The Reverse of {n} is {rev}") 