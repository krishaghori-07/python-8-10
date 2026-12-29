'''
date parsing-parsing means converting a date written as string into a python datetime object.
'''
import datetime
date_string = "29-12-2026"
date_object = datetime.datetime.strptime(date_string, "%d-%m-%Y")

print("date object:",date_object)
print("year:",date_object.year)
print("month:",date_object.month)
print("day:",date_object.day)