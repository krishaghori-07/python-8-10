#find numbers greater than 10.
numbers=[5,10,15,20,25,30]

def check(x):
    return x>10

result=list(filter(check,numbers))
print(result)