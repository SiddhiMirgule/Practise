# user defined function
#
# def hello(n):
#     print("hello,", n)
#
# name = input("What's your name ?: ")
# hello(name)

#create our own function
# def hello(to="world"):
#     print("hello,", to)
# #output using function
# name = input("enter your name: ")
# hello(name) #this will takr the value passed
# #output without passing the expected arguments
# hello() #this will take the default value passed

def main():

    #output using own function
    name = input("Whats your name ? : ")
    hello(name)

    #output without passing the expected arguments
    hello()

#creating function
def hello(to="world"):
    print("hello,",to)

main()


