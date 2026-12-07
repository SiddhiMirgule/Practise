#dict dicts or dictionaries allows you to associat keys with values
# associate with a key with a value

#Hemione = Gryffindor
#Harry   = Gryffindor
#Ron     = Gryffindor
#Draco   = Slytherin

#we could use list to accomplish this  :
students = ["Hermione", "Harry", "Ron" , "Draco"]
houses =["Grffindor", "Grffindor", "Gryfindor", "Slytherine"]
for i in range(len(students)):
        print(students[i] , "=" , houses[i])

    # list makes it a bit cumbersome
    
#dictonaries
students ={
    "Hermione" : "Grffindor",
    "Harry" : "Griffindor",
    "Ron" : "Griffindor" ,
    "Draco" : "Slytherin",
}
for student in students:
    print(student,":", students[student])