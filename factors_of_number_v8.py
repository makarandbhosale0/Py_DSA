# Print all the factors of a given number

# [Brute Force]
# TC -> O(n)
# SC -> O(k) where k is the number of factors

num = 20
result = []
for i in range(1, num):
    if num % i == 0:
        result.append(i)
print(result)


# [Better]
# TC -> O(n/2)
# SC -> O(k) where k is the number of factors

result = []
num = 27
for i in range(1, num//2):
    if num % i == 0:
        result.append(i)
result.append(num)
print(result)


# [Optimal]
# TC -> O(sqrt(n))
# SC -> O(k) where k is the number of factors

from math import sqrt
num = 36
result = []
for i in range(1, int(sqrt(num)) + 1):
    if num % i == 0:
        result.append(i)
        if i != num // i:
            result.append(num // i)
print(sorted(result))