import math

def disc_x(a: float, b: float, c: float):
    disc = b**2 - 4 * a * c

    if disc > 0:
        x1 = (-b + math.sqrt(disc)) / (2 * a)
        x2 = (-b - math.sqrt(disc)) / (2 * a)
        print(f"Two roots:\nx1 = {x1:.2f}\nx2 = {x2:.2f}")

    elif disc == 0:
        x1 = -b / (2 * a)
        print(f"One root:\nx1 = {x1:.2f}")

    else:
        print("No real roots")


a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

disc_x(a, b, c)