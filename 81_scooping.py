'''
scoping in python:scope refers to the area of a program where a variable can be accessed or used.
- python has four main types of scope
-commonly remembered as LEGB
1.local scope
2.Enclosing scope
3.Global scope
4.Built-in scope 
'''
'''
1.local scope:A variable created inside a function is called a local variable
'''
def display():
    name="krisha"
    print("Name:",name)

display()
