import os

# Specify the directory path you want to list files from
path = "."   # . ka matlab current directory

# list all files and directories in the specified path
files = os.listdir(path)

# print the list of files and directories
for item in files:
    print(item)
