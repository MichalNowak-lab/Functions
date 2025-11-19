from os import remove


def f(text):
    lenght = len(text)
    word = ''
    if lenght == 0:
        return ''
    elif lenght == 1:
        return text
    else:
        for ch in range(lenght):
            word+=text[ch]+'-'
    if word[-1] == '-':
        word = word[:-1]
    return word
print(f('UE'))
