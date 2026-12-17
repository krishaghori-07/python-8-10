'''
1.sorted:-the sorted() function is used to arrange elements in a particular order.
-it can arrange:
-numbers from smallest to largest.
-numbers from largest to smallest.
-names alphabetically.
-words according to their length.
syntax:
sorted(iterable,key=none,reverse=False)
'''
#1.ASCENDING ORDER
numbers=[40,10,30,20,50]
result=sorted(numbers)
print(result)