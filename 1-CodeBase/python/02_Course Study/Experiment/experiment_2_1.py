import math

a   =   float(input("Enter a number:"))

if  a == -1:
    print("Error: a cannot be -1.")
else:
    ans =   (math.cos(math.radians(50))+math.sqrt(37.5))/(a+1)

    print(f"{ans:.3f}")