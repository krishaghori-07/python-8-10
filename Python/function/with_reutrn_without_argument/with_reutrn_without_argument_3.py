#student total marks
def total_marks():
    a=int(input("enter english marks:"))
    b=int(input("enter maths marks:"))
    c=int(input("enter computer marks:"))

    total=a+b+c

    return total

result=total_marks()

print("total marks:",result)