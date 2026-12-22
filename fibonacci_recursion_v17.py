# Find the fibonacci number using recursion
# f(7) = f(6) + f(5) -> f(n) = f(n-1) + f(n-2)

# TC -> O(2^n) -> exponential time complexity
# SC -> O(2^n) -> due to recursion stack space


def func(n):
    if n <= 1:
        return n
    return func(n - 1) + func(n - 2)