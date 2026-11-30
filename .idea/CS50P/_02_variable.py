x = 5
y = 10

print(x+y)

#other ways to do so
a =int(input("whats your 1st number ?:  "))
b = int(input('whats your 2nd number ?:  '))

print("number1 + number2 =",a+b)
print("number1 - number2 =", a - b)
print("number1 x number2 =",a*b)
print("number1 / number2 =",a/b)

# taking input n typecasting it

#take input and typecast into integer but we need to convert the decimal to float first
x = input("Enter number and get result type casted into INTEGER:")
print(int(float(x)))

#take the input and type cast the number into float
y = input("Enter number and get result type casted into FLOAT:")
print(float(y))

#take input and round off the given number
#round(number,till what digit it should be round off (till what decimal))
z = round(float(input("enter a number :")),2)
print(z)
#alternate way to do this is
print(f"{z:.2f}")
print(f"{z:.3f}")