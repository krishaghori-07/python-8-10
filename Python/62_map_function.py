#convert names into uppercase
names=["abc","efg","mno","xyz"]

def uppercase(name):
    return name.upper()

result=list(map(uppercase,names))
print(result)