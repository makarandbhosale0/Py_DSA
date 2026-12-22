# Store frequency in dictionary
# Frequency map / Dictionary

num = [5,6,7,1,9,111,1,1,5,1,1]

# [Method 1]
# TC -> O(n)
# SC -> O(k) where k is the number of unique elements

freq_map = dict()
for i in range(0,len(num)):
    if num[i] in freq_map:
        freq_map[num[i]] += 1
    else:
        freq_map[num[i]] = 1

print(freq_map)


# [Method 2]
# TC -> O(n)
# SC -> O(k) where k is the number of unique elements

hash_map = dict()
n = len(num)
for i in range(n):
    hash_map[num[i]] = hash_map.get(num[i], 0) + 1

print(hash_map)