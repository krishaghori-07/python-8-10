import datetime
date1=datetime.date(2026, 12, 25)
date2=datetime.date(2026, 12, 15)

if date1>date2:
    print("date 1 is greater.")
elif date1<date2:
    print("date 2 is greater.")
else:
    print("both dates are equal.")