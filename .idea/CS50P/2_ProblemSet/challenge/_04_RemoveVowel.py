# remove vowels from a string
def main():
    text = "education"
    print(r_vowel(text))

def r_vowel(text):
    s = ""
    for i , c in enumerate(text):
        if c.lower() in "aeiou" :
            s = s
        else:
            s = s + c
    return s

main()
