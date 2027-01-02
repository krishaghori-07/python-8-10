'''
what is try except?
-try:contains code that may generate and error.
-except:handles the error if it occurs.
'''
try:
    a=10
    b=0

    print(a / b)

except:
    print("something went wrong")