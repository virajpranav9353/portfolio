import os

os.system("notepad my_note.txt")


file_name = "my_note.txt"

with open(file_name,"w") as file:
    file.write("Hello! I Am Dragon.\n")
    file.write("this file is created.")

print(f"{file_name} has been created successfully.")