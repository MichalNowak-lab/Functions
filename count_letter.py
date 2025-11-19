def letter_counter(check, word):
    i = 0
    for letter in word:
        if letter == f'{check}':
            i+=1
    print(f'The number of letter "{check}": {i}')