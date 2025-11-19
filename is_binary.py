def isbinary(n):
    n = str(n)
    for number in n:
        if number != '0' and number != '1':
            return False
    return True