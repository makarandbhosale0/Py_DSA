# Recursion
# Q- Print hello 4 times
# TC -> O(n+1) ~ O(n)
# SC -> O(n+1) ~ O(n)


# [HEAD recursion]
count = 0
def fun():
    if count == 4:
        return
    print("Hello")
    count += 1
    fun()

fun()


# [TAIL recursion] -> backtracking recursion
count_tail = 0
def tail_fun():
    if count_tail == 4:
        return
    tail_fun()
    print("Hello")
    count_tail += 1

tail_fun()