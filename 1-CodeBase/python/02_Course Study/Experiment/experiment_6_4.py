import datetime

birthday_s = input("your birthday is ")

birthday = datetime.datetime.strptime(birthday_s, "%Y-%m-%d").date()

today = datetime.date.today()

birthday = birthday.replace(year=today.year)

if birthday < today:
    birthday = birthday.replace(year=today.year + 1)

day_left = (birthday - today).days
print(day_left)
