file=input("File name:")    #this ask the person the file's name
filename=file.strip().lower()   #this put it in lowercase and remove all space
#file and filename are strings

#the program check the name of the file and return the type of file
if filename.endswith(".gif"):
    print("image/gif")
elif filename.endswith(".jpg"):
    print("image/jpeg")
elif filename.endswith(".jpeg"):
    print("image/jpeg")
elif filename.endswith(".png"):
    print("image/png")
elif filename.endswith(".pdf"):
    print("application/pdf")
elif filename.endswith(".txt"):
    print("text/plain")
elif filename.endswith(".zip"):
    print("application/zip")
else:
    print("application/octet-stream")       #it return the message if the file ends with other suffix or has no suffix at all

