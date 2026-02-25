#To Determine the no.of Positive,Negative & Zeros and terminate program when input is -1 and count.
p = 0
n = 0
z = 0 
while 1:
    num = int(input("Enter any integer : "))
    if num>0:
        p += 1
    elif num<0 and num!= -1:
        n += 1
    elif num == -1:
        break
    else:
        z += 1
print(f"The no.of Postive,Negative and Zeros are : {p},{n},{z}")  