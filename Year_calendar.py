import calendar
choice = "Y"

while choice == "Y":
    year = int(input("Enter the year: "))
    print(calendar.calendar(year))
    choice = str.input("Wanna need another years calendar?(Y/N):").upper()