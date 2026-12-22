# check if the string is palindrome or not using recursion and looping

s = "nitin"

# [LOOPING]
# TC -> O(n)
# SC -> O(1)

n = len(s)
left = 0
right = n - 1
while left < right:
    if s[left] != s[right]:
        print("Not Palindrome")
        break #return false
    left += 1
    right -= 1
print("Palindrome") # return true

# [RECURSION]
# TC -> O(n/2) ~ O(n)
# SC -> O(n/2) -> due to recursion stack space

def func(s, left, right):
    if left >= right:
        return True
    if s[left] != s[right]:
        return False
    return func(s, left + 1, right - 1)