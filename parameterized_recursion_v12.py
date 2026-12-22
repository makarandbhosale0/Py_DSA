# Recursion using parameters
# Q- Print 1 to N using recursion

# [HEAD recursion]
def head_fun(i,n):
    if i > n:
        return
    print(i)
    head_fun(i+1,n)

head_fun(1,4)


# [TAIL recursion] -> backtracking recursion
def tail_fun(i,n):
    if i > n:
        return
    tail_fun(i+1,n)
    print(i)

tail_fun(1,4)