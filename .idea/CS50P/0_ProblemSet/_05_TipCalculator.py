# tip calculator
def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")


def dollars_to_float(d):
#TODO
#given $50.00 as input, it should return 50.0.
    amount= float(d.strip("$"))
    return amount

def percent_to_float(p):
# TODO
#given 15% as input, it should return 0.15
    percentage = float(p.strip("%"))
    percentage = percentage/100
    return percentage


main()