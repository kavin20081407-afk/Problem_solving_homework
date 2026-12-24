def is_leap(year):
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        return True
    else:
        return False


years = [1600, 1900, 2000, 2004, 2023, 2024, 2025, 2026, 2027, 2028]

print("Leap Year Results:")

for year in years:
    if is_leap(year):
        print(year,"Leap year")
    else:
        print(year, "Not a leap year")