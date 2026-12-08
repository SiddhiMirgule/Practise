# remove vowel
def main():
    while True:
        str = input("Input : ")
        print(r_vowel(str))

def r_vowel(text):
    s = ""
    for i , c in enumerate(text):
        if c in "AEIOUaeiou":
            s = s
        else :
            s = s + c
    return s

main()
