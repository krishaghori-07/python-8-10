'''
1.filter():the filter function in python is used to filter out items from 
           a list based on a given condition.
        -it checks every item and keeps only those items for which the condition returns true.
        -for example,if you have 10 numbers and want to find only even numbers,you can use filter function.
'''
numbers=[1,2,3,4,5,6,7,8,9,10]
def even(x):
    return x % 2 == 0

result=list(filter(even,numbers))

print(result)