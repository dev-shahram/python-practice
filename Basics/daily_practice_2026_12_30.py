# Daily Practice - 30 Dec 2026
# Topic: datetime module basics (date, timedelta, strftime)

from datetime import date, timedelta

# 1. date() creates a date with year, month and day
exam_day = date(2027, 1, 4)
print("Ideology paper:", exam_day)

# 2. timedelta adds or subtracts days from a date
revision_day = exam_day - timedelta(days=1)
print("Revision day:", revision_day)

# 3. Subtracting two dates gives the gap in days
today = date(2026, 12, 30)
print("Days left for the paper:", (exam_day - today).days)

# 4. strftime formats a date in a readable way
print("Formatted:", exam_day.strftime("%d %B %Y"))

# 5. weekday() gives the day number, Monday is 0
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
print("Paper day:", days[exam_day.weekday()])
