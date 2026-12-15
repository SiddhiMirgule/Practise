#  implement a program that prompts the user for a date, anno Domini, in month-day-year order,
#  formatted like 9/8/1636 or September 8, 1636,
#  wherein the month in the latter might be any of the values in the list

def main():
    months = {
        "January": 1,
        "February": 2,
        "March": 3,
        "April": 4,
        "May": 5,
        "June": 6,
        "July": 7,
        "August": 8,
        "September": 9,
        "October": 10,
        "November": 11,
        "December": 12
    }
    while True :
        try :
            date = input("Date: ")

            if "/" in date:
                month , day , year = date.split("/")
                month = int(month)
            else:
                date = date.replace(",","")
                month, day, year = date.split()
                month = month.title()
                month = months[month]

            day = int(day)
            year = int(year)

            if 1 <= month <= 12 and  1 <= day <= 31 :
                print(f"{year}--{month:02}--{day:02}")
                break


        except (ValueError , KeyError):
            pass


main()