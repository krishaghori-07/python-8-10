import datetime

date=datetime.date(2027, 1, 15)
new_date=date - datetime.timedelta(days=5)

print("orginal date:",date)
print("New date:",new_date)
