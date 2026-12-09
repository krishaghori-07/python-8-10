#shopping discount calculator
def shopping_discount():
    print("\n======shopping store==============")
    product=input("enter product name:")
    price=float(input("enter product price:"))
    quantity=int(input("enter product quantity:"))

    total=price*quantity

    print("\n=========discount details==============")
    if total>=10000:
        discount=total*0.25
    elif total>=5000:
        discount=total*0.15
    elif total>=2000:
        discount=total*0.10
    else:
        discount=total*0.05

    final_price=total-discount

    print("product name:",product)
    print("product price:",price)
    print("quantity:",quantity)
    print("total amount:",total)
    print("discount:",discount)

    return final_price

bill=shopping_discount()

print("\n===================final bill==============================")
print("final amount after discount:",bill)
if bill>=5000:
    print("you are a premium customer")
else:
    print("thank you for shopping")

