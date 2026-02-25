#To print numbers b/w 100 to 200 whose sum in digits is even.
print("Numbers between 100 and 200 with even digit sums :")
for num in range(100, 201):
    s = num // 100 + (num // 10) % 10 + num % 10
    if s % 2 == 0:
        print(num)