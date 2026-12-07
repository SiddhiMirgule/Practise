#insert underscore after every vowel
def main():
    text = "education"
    print(insert_(text))

def insert_(text):
    s =""
    for i,c in enumerate(text):
        if c in "aeiou":
            s = s + c + "_"

        else:
            s = s + c
    return s

main()