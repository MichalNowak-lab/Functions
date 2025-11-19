def f(dice):
    dice = str(dice)
    top_repeats = dice.count(dice[0])
    number = dice[0]
    for ch in dice:
        if dice.count(ch)>=top_repeats:
            number = ch
            top_repeats = dice.count(ch)
    return number
print(f(2133))