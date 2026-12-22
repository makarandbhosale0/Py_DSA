# Reverse an array using recursion from given points
# nums[L], nums[R] = nums[R], nums[L]
# Alternate: nums.reverse() / nums[::-1] -> inbuilt methods
# TC -> O(n/2) ~ O(n)
# SC -> O(n/2) ~ O(n) -> due to recursion stack space

num = [1,2,3,4,5,6,7,8,9,10]
left = 0
right = len(num)-1

def reverse_array(nums, L, R):
    if L >= R:
        return
    nums[L], nums[R] = nums[R], nums[L]
    reverse_array(nums, L+1, R-1)

def func(nums, L, R):
    reverse_array(nums, L, R)
    return nums