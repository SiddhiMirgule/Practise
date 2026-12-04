#implement a program that prompts the user for the name of a file and then outputs that file’s media type if the file’s name ends, case-insensitively

e = input("File name: ").strip().lower()

if e.endswith(".gif"):
    print("image/gif")
elif e.endswith(".jpg"):
    print("image/jpg")
elif e.endswith(".jpeg"):
    print("image/jpeg")
elif e.endswith(".png"):
    print("image/png")
elif e.endswith(".pdf"):
    print("application/pdf")
elif e.endswith(".txt"):
    print("application/txt")
elif e.endswith(".zip"):
    print("application/zip")
else:
    print("application/octet-stream")

#other way
e = input("File name: ").strip().lower()
extention = e.split(".")[1]

if extention == "gif":
    print("image/gif")
elif extention == "jpg":
    print("image/jpg")
elif extention == "jpeg":
    print("image/jpeg")
elif extention == "pdf":
    print("application/pdf")
else:
     print("application/octet-stream")