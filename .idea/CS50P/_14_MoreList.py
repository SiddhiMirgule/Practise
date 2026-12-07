# list is a list of multiple values
#index oflist
student =["Hermione" , "Harry" , "Ron"]
print(student[0])
print(student[1])
print(student[2])

#this will give same result as above
for s in student:
    print(s)

#length
#  length of the list is taken into consideration range is length of the input student list
# this print name with count

for i in range(len(student)):
    print(i+1 , student[i]) # indexing starts from 0

