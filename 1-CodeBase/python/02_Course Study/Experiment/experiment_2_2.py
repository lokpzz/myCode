money = float(input("Enter the amount of money you have:"))
year = int(input("Enter the year you want to save for:"))
rate = float(input("Enter the interest rate (as a decimal):"))
interest = money * (1 + rate) ** year - money
print(f"The interest earned after{year},years is:{interest:.2f}")

