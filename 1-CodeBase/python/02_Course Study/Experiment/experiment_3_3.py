def rev_str(s: str):
    if len(s) <= 1:
        return s
    # return s[-1] + rev_str(s[:-1])
    return rev_str(s[1:]) + s[0]


s = input("s:")
print(rev_str(s))
