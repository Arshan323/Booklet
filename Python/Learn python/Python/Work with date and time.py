from datetime import date, datetime, timedelta

today = date.today()

print(f"Today's date is : {today}")
print("Date : ",today.day,today.month,today.year)
print("Today's weekday :",today.weekday())

'''
Monday = 0
Tuesday = 1
wednesday = 2
Thursday = 3
Friday = 4
Saturday = 5
Sunday = 6
'''

now = datetime.now()
print(now)
print(now.strftime("%Y"))

print(now.strftime("%y"))
'''
python.org
3.14
library
datetime
'''
print(now.strftime("%a,%d,%B,%y"))

print(now.strftime("%b - %I:%M:%S %p"))


print(timedelta(days=365,hours=8))
time = datetime.now() + timedelta(days=365,weeks=10)
print(time)





