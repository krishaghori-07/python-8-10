#shopping bill
def shopping():
    product=input("enter product name:")
    price=int(input("enter product price:"))
    quantity=int(input("enter quantity:"))

    total=price*quantity

    print("\n-------------------shopping bill----------------------------")
    print("product:",product)
    print("price:",price)
    print("quantity:",quantity)
    print("total amount:",total)

shopping()