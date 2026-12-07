# character counter
# count number of vowels in the input

def main():
    str = input("Enter the string: ")
    print(f"Total vowels :",c_vowels(str))

def c_vowels(str):
    count =0
    for i , c in enumerate(str):
        print(f"{i} : {c}")

        str.lower()
        if c in "aeiou":
            count += 1
    return count
main()

