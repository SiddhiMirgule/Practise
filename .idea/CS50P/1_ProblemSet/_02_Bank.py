#implement a program that prompts the user for a greeting.
# If the greeting starts with “hello”, output $0
#If the greeting starts with an “h” (but not “hello”), output $20.
#Otherwise, output $100

while True:
    g = input("Enter your greeting : ").strip().lower()

    if g.startswith("hello"):
        print("$0")
    elif g.startswith("h") and g.startswith != "hello":
        print("$20")
    else:
        print("$100")
