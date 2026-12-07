# snake case to camel case

def main():
    text = input("Enter your text: ")
    print(toSnake(text))

def toSnake(text):
    s = ""
    capitalize = False

    for i ,c in enumerate (text) :
        if i == 0 :
            capitalize = True
        elif c =="_" :
            capitalize = True
        elif capitalize :
            s = s + c.upper()
            capitalize = False
        else:
            s = s + c
    return s
main()
