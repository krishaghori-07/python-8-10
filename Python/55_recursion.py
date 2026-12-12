#sum of numbers from 1 to 5
def total(num):
    if num==1: 
        return 1
    else:
        return num+total(num-1)

print("sum=",total(5))