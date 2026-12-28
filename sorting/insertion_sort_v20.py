# Insertion Sort

# TC -> O(N(N+1)/2) -> O(N^2) -> quadratic time complexity
# SC -> O(1) -> constant space complexity

nums = [3,5,6,4,8,9,10,7,1]

n = len(nums)
for i in range(1,n):
    key = nums[i]
    j = i-1
    while j>=0 and nums[j] > key:
        nums[j+1] = nums[j]
        j -= 1
    nums[j+1] = key

print(nums)