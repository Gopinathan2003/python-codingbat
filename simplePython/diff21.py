def diff21(n):
    if n > 21:
        return (n - 21) * 2
    else:
        return 21 - n


# Test cases
print(diff21(19))  # 2
print(diff21(10))  # 11
print(diff21(21))  # 0