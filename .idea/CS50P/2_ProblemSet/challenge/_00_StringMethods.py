# 40 built-in string methods that return new values without modifying the original string

text = "  SiddhiMukeshMirgule riya  "

# 1. Case Conversion
print("# 1. Case Conversion")
print(text.lower()) #lowercase
print()
print(text.upper()) #uppercase
print()
print(text.capitalize()) #only first character is capitalize
print()
print(text.title()) #first letter capital
print()
print(text.swapcase()) #lowecase to uppercase and vice versa
print()
print(text.casefold()) #aggressively converts to lowercase
print()

# 2. Trimming and Replacing
print("# 2. Trimming and Replacing")
print(text.strip())
print(text.lstrip()) #trim space from left side
print(text.rstrip()) #trim space from right side
print()
print(text.replace("i","j")) #replace i with j
print()
print(text.removeprefix("Siddhi")) #remove start
print(text.removesuffix("ya")) #remove ending
print()

# 3. Splitting and Joining
print("# 3. Splitting and Joining")
# print(text.split("-",1)) #
# print()
# print(text.splitlines())
# print()
# print(text.partition("5")) #string into 3 part tuple (before,seperator,after)
# print()
#print(text.join("om"))#

# 4. Searching and counting
print("# 4. Searching and counting")
print(text.lower().find("sid"))
print(text.rfind("ri")) # return lowest/highest index where the substring is found
# -1 if absent
print()
print(text.lower().index("sid"))
print(text.rindex("ri"))#same as .find()/.rfind()
#raises ValueError if not found
print()
print(text.count("i"))#count of apperance of the substring
print()
#returns true or false depending upon the start or end of the string
print(text.startswith("  Siddhi"))
print(text.endswith("om"))

# 5. Character Checks
print("# 5. Character Checks")
# returns true if all characters in the string match the condition
# string should not be empty
print(text.isalpha()) # letters only
print()
# numbers/ digits only
print(text.isnumeric())
print(text.isdigit())
print(text.isdecimal())
#letters and numbers only (no spaces or symbols)
print(text.isalnum())
#whitespace only
print(text.isspace())
#check casing rules
print(text.islower())
print(text.isupper())
print(text.istitle())

# 6. Alignment and formatting
print("# 6. Alignment and formatting")
print(text.center(2,"-"))
print(text.ljust(6,"."))
print(text.rjust(6,"."))
#string.zfill(width)
print()
print(text.zfill(5))
str = "42"
print(str.zfill(5))
#.format()
name = "siddhi"
score = 92
print("Player {} score {} points.".format(name,score))
print("way : 2")
print("Player {n} scored : {s} points.".format(n= name, s = score))
print("way : 3")
print(f"Player : {name}  scored : {score} points.")



