def even_neg(x,y):
    total = 0
    for numer in range(x,y):
        if numer <0 and numer % 2 == 0:
            total += 1
    return total
print(even_neg(-1,11))