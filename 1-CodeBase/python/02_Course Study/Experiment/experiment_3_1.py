def gcd(a: int, b: int):
    # if b > a:
    #     a = a + b
    #     b = a - b
    #     a = a - b
    # if a % b == 0:
    #     return b
    # else:
    #     a = a % b + b
    #     b = a - b
    #     a = a - b
    #     return gcd(a, b)

    # 使用循环解法
    if b > a:
        a, b = b, a
    while a % b != 0:
        a, b = b, a % b
    return b


a = int(input("a:"))
b = int(input("b:"))
print(f"a与b的最大公约数是{gcd(a, b)}")
