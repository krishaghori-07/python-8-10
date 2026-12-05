#rectangle area
def rectangle():
    length=int(input("enter length:"))
    width=int(input("enter width:"))

    area=length*width
    perimter=2*(length+width)

    print("length:",length)
    print("width:",width)
    print("Area:",area)
    print("perimeter:",perimter)

rectangle()
