'''
date formatting-formatting means converting a datetime object into a string in the required date format.
'''
import datetime

today=datetime.datetime.now()

formatted_date=today.strftime("%d-%m-%Y")

print("Formatted date:",formatted_date)