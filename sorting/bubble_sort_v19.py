# Bubble sort -> Adjacent swap
# compare 1st and 2nd element,n and n+1 if 1st is greater than 2nd then swap them

# TC -> O(N(N+1)/2) -> O(N^2) -> quadratic time complexity
# SC -> O(1) -> constant space complexity

nums = [5,1,6,8,2,4,9]

n = len(nums)
for i in range(n-2,-1,-1):
    is_swap = False
    for j in range(0,i+1):
        if nums[j] > nums[j+1]:
            nums[j], nums[j+1] = nums[j+1], nums[j]
            is_swap = True
    if is_swap == False:
        break

print(nums)