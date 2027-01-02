import datetime
date=input("enter date(DD-MM-YYYY):")
days=int(input("enter number of days:"))

date1=datetime.datetime.strptime(date,"%d-%m-%Y").date()

new_date=date1+datetime.timedelta(days=days)

print("New date:",new_date.strftime("%d-%m-%Y"))
