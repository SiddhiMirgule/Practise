# for _ in range(3):
#     print("#")

#other way
print("other way")
def main():
    print_column(3)

def print_column(height):
    for _ in range(height):
        print("#")

main()

#other way
print("other way")
def main():
    print_row(4)
def print_row(width):
    print("?" * width)
main()