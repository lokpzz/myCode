def total_salary(sales: float):
    base_salary = 2000
    commission = 0
    if sales <= 3000:
        commission = 0
    elif sales <= 7000:
        commission = (sales - 3000) * 0.1
    elif sales <= 10000:
        commission = (7000 - 3000) * 0.1 + (sales - 7000) * 0.15
    else:
        commission = (7000 - 3000) * 0.1 + (10000 - 7000) * 0.15 + (sales - 10000) * 0.2
    return base_salary + commission


sales = float(input("sales:"))
print(total_salary(sales))
