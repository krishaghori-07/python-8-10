#percentage calculator
def percentage(english,maths,computer):
    total=english+maths+computer
    per=total/3

    return per

a=int(input("enter english marks:"))
b=int(input("enter maths marks:"))
c=int(input("enter computer marks:"))


result=percentage(a,b,c)

print("percentage:",result,"%")