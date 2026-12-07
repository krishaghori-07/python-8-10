#student marks
def marks(name,english,maths,computer):
    total=english+maths+computer
    print("\n student name:",name)
    print("english",english)
    print("maths:",maths)
    print("computer:",computer)
    print("total marks:",total)

name=input("enter student name:")
a=int(input("enter english marks:"))
b=int(input("enter maths marks"))
c=int(input("enter computer marks:"))
marks(name,a,b,c)