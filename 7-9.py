def sum_choice(number,even):
    number = str(number)
    total = 0
    if even==True:
        for numer in number:
            if int(numer)%2==0:
                total+=int(numer)

    elif even == False:
        for numer in number:
            if int(numer)%2!=0:
                total+=int(numer)
    return total
print(sum_choice(20576,False))