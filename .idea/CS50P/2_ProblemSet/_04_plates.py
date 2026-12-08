# “All vanity plates must start with at least two letters.”
# “… vanity plates may contain a maximum of 6 characters (letters or numbers) and a minimum of 2 characters.”
# “Numbers cannot be used in the middle of a plate; they must come at the end. For example, AAA222 would be an acceptable … vanity plate; AAA22A would not be acceptable. The first number used cannot be a ‘0’.”
# “No periods, spaces, or punctuation marks are allowed.”

def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("valid")
    else:
        print("invalid")

def is_valid(p):
   if not(p.isalnum() and p[:2].isalpha() and 2 <= len(p) <= 6 ):
       return False

   number_started = False

   for c in p:
       if c.isdigit():

           if not number_started and c == "0":
             return  False

           number_started = True

       elif number_started:
           return False

   return True

main()