from datetime import date , time , datetime
today = date.today()
now = datetime.now()
print("Today's date:", today)
print("Current time:", now)
print("\nData components", today.year, today.month, today.day)