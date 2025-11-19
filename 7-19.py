def f(n):
    total = 0
    n = str(n)
    for i in n:
        if n.count(i)>1:
            total +=int(i)
    return total
print(f(513553007))