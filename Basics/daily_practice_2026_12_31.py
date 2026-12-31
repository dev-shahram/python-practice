# Daily Practice - 31 Dec 2026
# Topic: enumerate() and zip() basics

subjects = ["Ideology", "Calculus", "AI", "Computer Networks", "Information Security"]
paper_dates = ["4 Jan", "5 Jan", "9 Jan", "11 Jan", "13 Jan"]

# 1. enumerate() gives index and value together
for number, subject in enumerate(subjects, start=1):
    print(number, subject)

# 2. zip() pairs items from two lists
for subject, paper_date in zip(subjects, paper_dates):
    print(subject, "paper:", paper_date)
