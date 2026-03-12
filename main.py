
import datetime, bday_messages

today = datetime.date.today()
next_birthday = datetime.date(2026, 7, 8)

days_away = next_birthday - today

print(today)
print(next_birthday)
print(days_away)

if today == next_birthday:
    print(bday_messages.random_message)
else:
    print(f"My next birthday is {days_away} days away.")