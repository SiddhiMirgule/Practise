name = "siddhi"
for c in name:
    print(c)

# with enumerate
for i , c in enumerate(name):
    print(f"{i} : {c}")

# add underscore
new_str =""
for i,c in enumerate(name):
    new_str = new_str + c +"_"
print(new_str)

# coding by my own for camel case to snake case
def main():
    text = input("Enter your text: ")
    print(camelToSnake(text))

def camelToSnake(s):
    str =""
    for i, c in enumerate(s):
       if c.isupper():
           if i != 0 :
               str = str + "_"
           str = str + c.lower()
       else:
        str = str + c
    return str
main()

# the global keyword

count = 10

def update():
    count = 20

update()
print(count)