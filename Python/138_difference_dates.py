'''
calculate difference between two dates.
'''
import datetime
date1=datetime.date(2026,12,25)
date2=datetime.date(2026,12,31)
difference=date2-date1
print("Date Difference:",difference.days,"days")