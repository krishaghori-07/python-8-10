#shopping total
def shopping():
    price=float(input("enter product price:"))
    quantity=int(input("enter quantity:"))
    total=price*quantity
    return total
bill=shopping()

print("total shopping bill:",bill)