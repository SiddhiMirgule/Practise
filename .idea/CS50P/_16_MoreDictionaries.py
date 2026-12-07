# multiple keys and values
# list of dict
students =[
    {"name":"Hermione", "house":"Gryffindor","patronus":"otter"},
    {"name":"Harry", "house":"Gryffindor","patronus":"Stag"},
    {"name":"Ron","house":"Gryffindor","patronus":"Jack Russell terrier"},
    {"name":"Draco","house":"Slytherin","patronus":"None"},
]
# enumerate to get counter alongside each dict
for index ,i in enumerate (students,start=1):
    print(index ,i["name"], i["house"], i["patronus"], sep=":")