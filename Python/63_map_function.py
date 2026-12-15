#Add 10 to every number
numbers=[10,20,30,40]

def add(x):
    return x+10

result=list(map(add,numbers))
print(result)