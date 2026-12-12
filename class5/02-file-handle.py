#file I/O
# CRUD Ops

from pathlib import Path
#import os

file_path = Path(__file__).parent / "sample.txt"
print(file_path)

# #READ
# file = open(file_path)
# print(file.read(6)) #num of char to read
# file.close()

# #Write operation
# file = open(file_path, "w")
# file.write("Hello World") #also creates files if does not exit on given path
# #print(file.read()) #error
# file.close()

# # update operation
# file = open(file_path, 'a')
# file.write("THis is a sample content")
# file.close()


# # delete operation
# os.remove(file_path)


# a+ , r+, w+ ===> read and write

# with open(file_path, "r+") as file:  # auto __enter__, __close__
#     print(file.read())
#     file.write("Jawan Pakistan")
#     print(file.read())

# # w+
# with open(file_path, "w+") as file:  # auto __enter__, __close__
#     file.write("Helloo world")
#     file.seek(0)
#     print(file.read())


# a+
with open(file_path, "a+") as file:  # auto __enter__, __close__
    #print(file.read())
    file.write("this is a sample txt file")
    file.seek(0)
    print(file.read())

