def get_rabbit(heads: int, feet: int):
    return (feet - 2 * heads) // 2


heads = int(input("head:"))
feet = int(input("feet:"))
rabbit = get_rabbit(heads, feet)
chicken = heads - rabbit
print(f"rabbit have {rabbit},chicken have {chicken}")
