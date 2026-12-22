#count the number of digits in an integer
# TC -> O(log10(n))

from math import *

# Method-1
n=5873
num=n
count=0
while num>0:
    count+=1
    num=num//10

print(count)

# Method-2

def countDigits(n):
    return floor(log10(n))+1

print(countDigits(5873))