# Find factorial of number using recursion
# TC -> O(n)
# SC -> O(n) -> due to recursion stack space

def func(n):
    if n == 1:
        return 1
    return n * func(n - 1)