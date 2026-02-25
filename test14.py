#TO print and check whether the given digit is palindrome or not.
str = input("Enter s string : ")
if str == str[::-1]:
    print(f"{str} is a Palindrome : {str[::-1]}")
else:
    print(f"{str} is not a Palindrome : {str[::-1]}")