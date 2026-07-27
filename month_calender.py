# printing specific month calendar 
import calendar
choice = "Y"
while choice == 'Y':
    year = int(input("Enter year: "))
    month = int(input("Enter month: "))
    print(calendar.month(year,month))
    choice = (input("Wanna see more months!...(Y/N): ")).upper()