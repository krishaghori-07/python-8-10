'''
map function-the map function in python is used to apply function to everyitem in a list.it returns the map oject which we can convert
into a list using list().
synatx-map(function,iterable(list,tuple))
'''
#double every number
numbers=[1,2,3,4,5]

def double(x):
    return x*2

result=list(map(double,numbers))
print(result)