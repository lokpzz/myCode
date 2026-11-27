def is_prime(n: int):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def get_prime(m: int, n: int):
    prime_numbers = []
    while m <= n:
        if is_prime(m):
            prime_numbers.append(m)
        m += 1
    return prime_numbers


m = int(input("m:"))
n = int(input("n:"))
ans = get_prime(m, n)
print(f"一共有{len(ans)}个素数，分别为{ans}")
