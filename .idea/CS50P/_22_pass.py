def main():
    # x = get_int()
    x = getInt("What's x ?")
    print(f"x is {x}")
#
# def get_int():
#     while True:
#         try:
#             return int(input("What's x? "))
#         except ValueError:
#             pass


#final refinement
def getInt(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            pass
main()