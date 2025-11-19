def f(password):
    password = str(password)
    duplicates = False
    for ch in password:
        letters = password.count(ch)
        if letters >1:
            duplicates = True
    if len(password)<6:
        return False
    elif duplicates:
        return False
    else:
        return True
print(f(""))


