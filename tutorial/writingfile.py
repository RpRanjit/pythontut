#pyhton writing files(.txt, .json, .csv)
import json
employees = {
    "name":"John",
     "roll": "Doe", 
     "stnad": "maggie"}
file_path = "output.txt"

# try:
#     with open(file_path, "a") as file:
#         for key, value in employees.items():
#             file.write(f"{key}: {value}" + "\n")
#         print(f"txt file '{file_path}' is updated.")
# except FileExistsError:
#     print(f"file named as '{file_path}' alredy exists.")

# in json format
# try:
#     with open(file_path, "a") as file:
#         json.dump(employees, file)   
#         print(f"txt file '{file_path}' is updated.")
# except FileExistsError:
#     print(f"file named as '{file_path}' alredy exists.")


with open(file_path, "r") as file:
    content = file.read()
    print(content)