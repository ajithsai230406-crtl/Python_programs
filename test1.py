#To find the greatest number among three numbers.
a = int(input("Enter any number : "))
b = int(input("Enter any number : "))
c = int(input("Enter any number : "))
if a>b and c<a:
    print(f"The number {a} is greatest")
elif b>a and c<b:
    print(f"The number {b} is greatest")
else:
    print(f"The number {c} is greatest")
