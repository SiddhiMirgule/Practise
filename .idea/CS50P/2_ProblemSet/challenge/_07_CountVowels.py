#count number of vowels in the string
str = "Hello World "
vowels ="aeiouAEIOU"
count = sum(1 for char in str if char in vowels)

print(count)