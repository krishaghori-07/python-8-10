'''
6.choices()- the choice() function selects multiple random element from given sequence(list,tuple or string).
'''
import random
fruits=["Apple","Mango","Banana","Orange","Grapes"]
result=random.choices(fruits,k=3)
print("select fruits:",result)
