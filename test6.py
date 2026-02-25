#To convert binary number into decimal number using while loop.
n = int(input("Enter any binary number : "))
dec = 0
i = 0
temp = n
while temp != 0:
    digit = temp % 10
    dec += digit*(2**i)
    temp //= 10
    i += 1
if n == {0,1}:
    print(f"The Binary number is {n} and The Decimal number is : {dec}")
else:
    print("Opps! Invalid input Enter only binary numbers :{0,1}")
