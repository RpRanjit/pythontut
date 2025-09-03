import os

file_path = "C:\\Users\\Dell\\OneDrive\\Desktop\\New Text Document (2).pdf"

if os.path.exists(file_path,):
    print(f"The location '{file_path}' exists.")
    if os.path.isfile(file_path):
        print("That is a file.")
else:
    print("That location doesn't exists.")