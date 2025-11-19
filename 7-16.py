def fibb(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    a,b = 0,1

    for i in range(3,n+1):
        next_value = a+b
        a = b
        b = next_value
    return b
print(fibb(5))