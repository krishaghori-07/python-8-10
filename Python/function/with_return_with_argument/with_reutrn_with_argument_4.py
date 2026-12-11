#simple intrest
#si=(p*r*t)/100
def intrest(p,r,t):
     return (p*r*t)/100

p=float(input("enter principal amount:"))
r=float(input("enter rate of intrest:"))
t=float(input("enter time:"))

result=intrest(p,r,t)

print("simple intrest:",result)