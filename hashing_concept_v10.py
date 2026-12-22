# Hashing concept
# prestoring some values in a data structure for faster retrieval like list/array, dictionary, etc.

# Q - print count of m[i] in n 

n = [5,3,2,2,1,5,5,7,5,10]
m = [10,111,1,7,5,67,2]

# [orthodox method] -> double for loop

for num in m:
    count = 0
    for x in n:
        if num == x:
            count += 1
    print(f"Count of {num} is {count}")


# [Hashing method] -> using dictionary / hashlist
# TC -> O(n + m)
# SC -> O(1)

l=11
hash_list = [0] * l

for num in n:
    hash_list[num] += 1

for num in m:
    if num <= l or num >= 10:
        print(0)
    else:
        print(hash_list[num])    