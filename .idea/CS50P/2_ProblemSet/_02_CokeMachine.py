#implement a program that prompts the user to insert a coin, one at a time, each time informing the user of the amount due.
def main():
    print(" Machine sells bottles of Coca-Cola (Coke) for 50 cents ")
    coke()

def coke():
    due = 50
    total = 0
    while due > 0:
        print(f"Amount due : {due}")
        coin = int(input("Amount Inserted: "))

        if coin in (25,10,5):
            total = total + coin
            due = 50 - total

        else :
            print("only 25 , 10 , 5 cents are accepted ")

    print(f"Amount Owed = {total - 50}")

main()