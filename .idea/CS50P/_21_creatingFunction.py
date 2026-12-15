# creating a function to get an Integer
# code better than before as it doesnt termiante when it doesnt get int as input
def main():
    x = get_int()
    print(f"x is {x}")

def get_int():
    while True:
        try:
            x = int(input("Wht's x ?"))
        except ValueError:
            print("x is not an integer ")
        else :
            break
    return x
main()

# still can improve
def main():
    x = get_int()
    print(f"x is {x}")

def get_int():
    while True:
        try:
            x = int(input("What's x/"))
        except ValueError:
            print("x is not an integer ")
        else:
            return x
main()

# same thing with fewer lines of code
def main():
    x = get_int()
    print(f"x is {x}")
def get_int():
    while True:
        try:
            return int(input("What's x?"))
        except ValueError:
            print("x is not an integer")

main()