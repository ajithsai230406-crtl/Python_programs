#To determine the Tax of an based on his salary acoording to the given data.
name = input("Enter the Employee name : ")
sal = int(input(f"Enter the salary of {name} : "))
tax = 0
fs = 0
if sal<1.5e5:
    print(f"{name} There is not Tax imposed for salary of {sal}")
elif sal >= 1.5e5 and sal < 3.e5:
    tax = sal*10/100
    fs = sal - tax
    print(f"The {name}'s salary is : {sal},for this 10% tax is imposed {tax} and final salary is : {fs}")
elif sal >= 3.e5 and sal < 5.e5:
    tax = sal*20/100
    fs = sal - tax
    print(f"The {name}'s salary is : {sal},for this 20% tax is imposed {tax} and final salary is : {fs}")
else:
    tax = sal*30/100
    fs = sal - tax
    print(f"The {name}'s salary is : {sal},for this 30% tax is imposed {tax} and final salary is : {fs}")
