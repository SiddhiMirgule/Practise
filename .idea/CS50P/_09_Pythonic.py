# ways to program that are sometimes only seen in python program

def main():
    x = int(input("Enter x: "))
    if event(x):
        print("Even")
    else:
        print("odd")

def event(x):
    return True if x % 2 == 0 else False

main()

# way 2
def main2() :
    n = int(input('Enter n: '))
    if even(n):
        print("even")
    else:
        print("odd")

def even(n):
    return n % 2 == 0

main2()