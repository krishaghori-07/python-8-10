import datetime
date=input("enter your birthdate(DD/MM/YYYY):")

birth_date=datetime.datetime.strptime(date,"%d/%m/%Y")

print("your birth date:",birth_date.strftime("%d-%m-%Y"))
print("birth year:", birth_date.year)
