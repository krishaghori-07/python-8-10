'''
Accept two dates from user and compare.
'''
import datetime
date1=input("enter First date(DD-MM-YYYY):")
date2=input("enter second date(DD-MM-YYYY):")

d1=datetime.datetime.strptime(date1,"%d-%m-%Y")
d2=datetime.datetime.strptime(date2,"%d-%m-%Y")

if d1>d2:
    print("First date is greater")
elif d1<d2:
    print("Second date is greater")
else:
    print("Both dates are equal")