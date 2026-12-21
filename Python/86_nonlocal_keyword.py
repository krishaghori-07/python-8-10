'''
nonlocal keyword:the nonlocal keyword allows and inner function to modify a variable belonging to its enclosing function.
'''
def outer():
    x=10

    def inner():
        nonlocal x
        x=50
    
    inner()
    print("value of x:",x)

outer()