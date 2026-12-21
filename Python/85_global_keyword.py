'''
global keyword:global keyword allows us to modify a global variable inside a function.
'''
x=10
def change():
    global x
    x=50

change()

print("value of x:",x)