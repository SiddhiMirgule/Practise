# implement a program in Python
# that prompts the user for mass as an integer (in kilograms) and then outputs the equivalent number of Joules as an integer.
# Assume that the user will input an integer.

#E = Energy in Joules
#m = Mass in kilograms
#c = Speed of light (299,792,458 m/s, approximately 300,000,000 m/s)

def main():
    m = int(input("Enter mass in Kg:  "))
    print(Einstien(m),"Joules")

def Einstien(mass):
    # E = mc^2
    c = 300000000
    E = mass * c **2

    return E

main()

