def numbers(n):
    n = int(n)
    num = str()
    for i in range(1,n+1):
        num+=str(i)
    return num
print(numbers(9))