def f(product_code):
    product_code = str(product_code)
    sum3 = int(product_code[0])+int(product_code[1])+int(product_code[2])
    n4 = int(product_code[3])
    if n4 == sum3%7:
        return True
    else:
        return False
print(f(7071))