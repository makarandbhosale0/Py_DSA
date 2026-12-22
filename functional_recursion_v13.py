# Functional recursion
# Q- sum of 1 to N

# TC -> O(n)
# SC -> O(n) -> due to recursion stack space

def func(n):
    if n == 1:
        return 1
    return n + func(n - 1)