#To use all Math modules functions.
import math
n = [90,3,2.5,3.7,16,30,4+6j]
print(f"The factorial of {n[-6]} is: {math.factorial(n[-6])}")
print(f"The square root of {n[-3]} is: {math.sqrt(n[-3])}")
print(f"The power of {n[4]} and {n[1]} is: {int(math.pow(n[4],n[1]))}")
print(f"The sine value of {n[-7]} is: {math.sin(n[-7])}")
print(f"The Tangent value of {n[-2]} is: {math.tan(n[-2])}")
print(f"The Pi of value is: {math.pi.__round__(2)}")
print(f"The Ceil of {n[2]} is: {math.ceil(n[2])}")
print(f"The GCD of {n[1]} & {n[0]} is: {math.gcd(n[1],n[0])}")