#calculate the simple intrest
def intrest():
    p=float(input("enter pricipal amount:"))
    r=float(input("enter rate:"))
    t=float(input("enter time:"))

    si=(p*r*t)/100

    return si

result=intrest()

print("simple intrest:",result)