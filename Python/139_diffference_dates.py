'''
calculate difference between two dates.
'''
import datetime
date1=input("enter first date(DD-MM-YYYY):")
date2=input("enter second date(DD-MM-YYYY):")

date1=datetime.datetime.strptime(date1,"%d-%m-%Y")
date2=datetime.datetime.strptime(date2,"%d-%m-%Y")

difference=abs((date2-date1).days)

print("Difference between dates:",difference,"days")