# valid age calculator

def calculate_min(age_years):
  DAYS_IN_YEAR = 365.25
  HOURS_IN_DAY = 24
  MIN_IN_HOUR = 60

  total_days = age_years * DAYS_IN_YEAR
  total_hours = total_days * HOURS_IN_DAY
  total_min = total_hours * MIN_IN_HOUR

  return round(total_days), round(total_hours), round(total_min)

while True:
  try:
    age = float(input("Enter your age in years: "))
    days, hours, min = calculate_min(age)

    print("\n You are approx: ")
    print(f" - {days} days old")
    print(f" - {hours} hours old")
    print(f" - {min} minutes old")

    again = input("Would you like to try again? (y/n)").strip().lower()

    if again != 'y':
      print("Good bye!")
      break

  except:
    print("Please enter valid number")