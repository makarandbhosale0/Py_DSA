# Armstrong Number
# 153 = 1^3 + 5^3 + 3^3 =  1 + 125 + 27 = 153
# TC -> O(log10(n))

n = 153
num = n
nod = len(str(n))
total = 0
while num > 0:
    last_digit = num % 10
    total += last_digit ** nod
    num = num // 10

if n == total:
    print("The number is an Armstrong number")  
else:
    print("The number is not an Armstrong number")