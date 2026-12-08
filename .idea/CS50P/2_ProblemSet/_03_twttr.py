# implement a program that prompts the user for a str of text and then outputs that same text but with all vowels (A, E, I, O, and U) omitted, whether inputted in uppercase or lowercase.

def main():
    while True:
        str = input("Input: ")
        print(with_v(str))

def with_v(str):
    for _ in range(len(str)):
        s = ""
        for c in str:
            if c !='a' and c !='A' and c !='e' and c !='E' and c !='I' and c !='i' and c !='o' and c !='O' and c !='u' and c != 'U':
                s = s + c

        return s


main()

