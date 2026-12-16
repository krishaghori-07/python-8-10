#odd numbers finding.
numbers=[1,2,3,4,5,6,7,8,9,10]
def odd(x):
    return x % 2 != 0

result=list(filter(odd,numbers))

print(result)