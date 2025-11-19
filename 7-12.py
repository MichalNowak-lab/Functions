def asterisk(n):
    n = int(n)
    ast = '*'
    if n == 0:
        ast = ''
    if n == 1:
        ast = '*'
    elif n>1:
        n-=1
        ast= '*'+'/*'*n
    return ast
print(asterisk(4))

