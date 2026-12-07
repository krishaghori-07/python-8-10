#simple intrest
def intrest(p,r,t):
    si=(p*r*t)/100

    print("principal amount:",p)
    print("rate",r)
    print("time",t)
    print("simple intrest:",si)

p=float(input("enter principal amount:"))
r=float(input("enter rate:"))
t=float(input("enter time:"))
intrest(p,r,t)