def coins(amount_to_pay):
    amount_to_pay = int(amount_to_pay)
    coins = 0
    while amount_to_pay !=0:
        if amount_to_pay >=5:
            amount_to_pay-=5
            coins+=1
        elif amount_to_pay>=2 and amount_to_pay<5:
            amount_to_pay-=2
            coins+=1
        elif amount_to_pay <2 and amount_to_pay>=0:
            amount_to_pay-=1
            coins+=1
    return coins
print(coins(23))