#rectangle area
def rectangle():
    length=int(input("enter length:"))
    width=int(input("enter width:"))

    area=length*width

    return area

result=rectangle()

print("Area of Rectangle:",result)