#implement a program that prompts the user for a time and outputs
# whether it’s breakfast time, lunch time, or dinner time.
# If it’s not time for a meal, don’t output anything at all.

time = input("What time is it ? : ")
hours, minutes = time.split(":")

hours = int(hours)
minutes = int(minutes)

hours = hours + minutes / 60

if 1 <= hours <= 24 :
    if 7 <= hours < 8 :
        print("breakfast time")
    elif 12 < hours < 13 :
        print("lunch time")
    elif 18 < hours < 19 :
        print("dinner time")
    else:
        print("spend this time according to u ")
else:
    print("Enter appropriate time")