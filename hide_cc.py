def hide(n):
    n = str(n)
    i = 0
    cc = ''
    for number in n:
        if i>=2 and i <=11:
            number = '*'
        cc += number
        i+=1
    return cc