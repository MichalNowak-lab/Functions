def f(number1,number2,number3):
    biggest = 0
    smallest = 0
    diff = 0
    if number1 >= number2 and number1 >= number3:
        biggest = number1
    elif number2 >= number1 and number2 >= number3:
        biggest = number2
    else:
        biggest = number3

    if number1 <= number2 and number1 <= number3:
        smallest = number1
    elif number2 <= number1 and number2 <= number3:
        smallest = number2
    else:
        smallest = number3
    diff = biggest - smallest
    return diff

print(f(2,12,8))