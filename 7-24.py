def f(expression):
    result = 0
    i = 0
    sign = 1 # 1 - positive, -1 - neg
    while i < len(expression):
        char = expression[i]
        if char == '+':
            sign =1
        elif char == '-':
            sign = -1
        else:
            result += sign*int(char)
        i+=1
    return result
print(f("2+3"))