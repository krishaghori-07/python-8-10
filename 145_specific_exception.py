try:
   a=int(input("enter first number:"))
   b=int(input("enter second number:"))

   print("Division:",a/b)

except ZeroDivisionError:
   print("cannot divide by zero")

except ValueError:
   print("please enter numbers only!")
  