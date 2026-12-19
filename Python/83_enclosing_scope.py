'''
3.enclosing scope:A varible declared inside an outer function and aceessed inside an inner function belong to the enclosing scope.
'''
def outer():
    name="python"

    def inner():
        print("Languages:",name)

    inner()

outer()