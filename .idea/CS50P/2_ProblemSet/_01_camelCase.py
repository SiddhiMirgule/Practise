# implement a program that prompts the user for the name of a variable in camel case
# and outputs the corresponding name in snake case.
# Assume that the user’s input will indeed be in camel case.

def main():
    text = input("Enter text: ")
    print(camelToSnake(text))

def camelToSnake(str):
    snakeCase =""

    for i,c  in enumerate(str):
        if c.isupper():
            if i != 0:
                snakeCase += "_"
            snakeCase += c.lower()
        else:
            snakeCase += c

    return snakeCase

main()