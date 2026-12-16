#find names starting with m
names=["chaitri","delisha","meet","mansi","darshan","ankit"]

def check(name):
    return name.startswith("m")

result=list(filter(check,names))
print(result)