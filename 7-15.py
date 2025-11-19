def people(detector):
    i = 0
    for n in detector:
        if n == '+':
            i+=1
        elif n =='-':
            i-=1
        if i >= 3:
            return True

    return False

print(people('+-+-+-+-'))