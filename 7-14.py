def calc(number1,number2,operator):
    total = 0
    number1 = int(number1)
    number2 = int(number2)
    if operator== '+':
        total= number1+number2
    elif operator == '-':
        total = number1 - number2
    elif operator == '*':
        total = number1 * number2
    elif operator == '%':
        total = number1 % number2
    elif operator == '**':
        total = number1 - number2
    return total
print(calc(2,3, "+"))