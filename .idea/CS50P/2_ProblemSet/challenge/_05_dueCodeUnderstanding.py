# another logic for the coke code
def main():
    coke()

def coke():
    total = 0
    due = 50
    while due > 0:
        print(f"Amount due :{due}")
        coin = int(input("coin inserted: "))
        if coin in (5,10,25):
            due = due - coin
            total = total + coin
        else :
            print("enter only 5,10,25")

    if due < 0 :
        print(f"Change owed = {total - 50}")

main()