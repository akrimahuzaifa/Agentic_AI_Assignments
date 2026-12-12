import datetime

# dt = datetime.date(2020,10,19) #setter func
# dt = datetime.datetime.today()
# print(dt)


# #tm = datetime.date(12,30,19)
# tmToday = datetime.datetime.now().strftime("%H:%M:%S %d-%m-%Y %p")

# #print(tm)
# print(tmToday)

import time
print(time.localtime(time.time()))
print(time.asctime(time.localtime(time.time())))
print(time.ctime())

target_date = datetime.datetime(2030, 12, 12)
current_date = datetime.datetime.now()
if  current_date > target_date:
    print("data has passed")
else:
    print("date has not passed")