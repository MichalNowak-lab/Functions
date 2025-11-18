###
# Calculates the sum of the digits in a number
#
def sum_digits(number):
    if number <0:
        number = abs(number)
    number = str(number)
    total = 0
    for i in range(len(number)):
        numer = int(number[i])
        total += numer
    return total

any_number = int(input('Enter integer number: '))
result = sum_digits(any_number)
print(f'The sum of the digits in the number {any_number} is {result}')