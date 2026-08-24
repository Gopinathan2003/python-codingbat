# Given 2 int values, return True if one is negative and one is positive. Except if the parameter "negative" is True, then return True only if both are negative.


def near_hundred(n):
    return abs(n - 100) <= 10 or abs(n - 200) <= 10


# Test cases
print(near_hundred(93))  # True
print(near_hundred(90))  # True
print(near_hundred(89))  # Falsezz