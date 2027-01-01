#calcultae age in days
import datetime
birth_date=datetime.date(2004, 8, 11)
today=datetime.date.today()
difference=today-birth_date
print("your age in days:",difference.days)