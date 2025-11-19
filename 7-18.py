from idlelib.replace import replace


def f(sentence):
    sentence = str(sentence)
    word = sentence.replace(' ', '')
    return word
print(f('a b c'))