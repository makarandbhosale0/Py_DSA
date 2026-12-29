# Q - merge two sort array 

# TC -> O(log`2`N)xN -> O(NlogN)
# SC -> O(N)

left = [1,2,3,4]
right = [1,1,2,3,4,6,7]

nums = [3,1,2,4,1,5,2,6,4]

def merge_array(left,right):
    result=[]
    n,m = len(left), len(right)
    i,j = 0,0

    while i<n and j<m:
        if left[i] <= right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1

    if i<n:
        while i<n:
            result.append(left[i])
            i+=1

    if j<m:
            while j<m:
                result.append(right[j])
                j+=1

    return result


# [MERGE SORT]

def merge_sort(arr):
     if len(arr)<=1:
          return arr
     mid = len(arr)//2
     left_arr = arr[:mid]
     right_arr = arr[mid:]
     left = merge_sort(left_arr)
     right = merge_sort(right_arr)
     return merge_array(left,right)


    



print(merge_sort(nums))
