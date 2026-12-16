#find positive number
numbers=[-10,20,-5,30,0,15]
def positive(x):
    return x>0

result=list(filter(positive,numbers))

print(result)