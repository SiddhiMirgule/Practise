# implement both rows and column
def main():
    print_square(3)

def print_square(size):
    # for each row in square
    for i in range(size):

        # for each brick in row
        for j in range(size):

            #print brick
            print("#" , end="")

        #print blank line
        print(" ")

main()

#other way
print("other way")
def main():
    print_square(3)

def print_square(size):
    for i in range(size):
        print_row(size)

def print_row(width):
    print("#" * width)

main()