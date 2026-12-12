#calculate the square cube of a number
#x is the lamba function's parameter. 
square=lambda x:x*x
cube=lambda x:x*x*x
num=int(input("enter a number:"))
print("number:",num)
print("square:",square(num))
#square(num) passes the value of num to x.
print("cube:",cube(num))