'''multiple except block to handle different errors.'''
try:
    num=int(input("enter number:"))

    result=100/num

    print("Result:",result)
except ValueError:
    print("invalid input.")
except ZeroDivisionError:
    print("cannot divide by zero!")
except Exception:
    print("some other error occured.")