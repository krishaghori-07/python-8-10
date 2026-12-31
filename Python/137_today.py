'''
check weather date is today
'''
import datetime
today=datetime.date.today()

date=input("enter date(DD-MM-YYYY):")

user_date=datetime.datetime.strptime(date,"%d-%m-%Y").date()

if user_date==today:
    print("date is today")
else:
    print("date is not today")