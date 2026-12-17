#sort using lambda function
numbers=[5,3,8,1,4]
result=sorted(numbers,key=lambda x:x*x)
print(result)