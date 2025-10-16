import os

os.system("notepad my_note.txt")
# Create and write to a file that opens in Notepad

file_name = "my_note.txt"

with open(file_name, "w") as file:
    file.write("Hello! This file is created using Python.\n")
    file.write("You can open it in Notepad.")

print(f"{file_name} has been created successfully.")
