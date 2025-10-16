import FreeSimpleGUI as sg
import os

# File to store tasks
DRAGON_FILE = "tasks.txt"

# Load existing tasks from file
def load_tasks():
    if os.path.exists(DRAGON_FILE):
        with open(DRAGON_FILE, "r") as file:
            return [line.strip() for line in file.readlines()]
    return []

# Save tasks to file
def save_tasks(tasks):
    with open(DRAGON_FILE, "w") as file:
        for task in tasks:
            file.write(task + "\n")

# Initial tasks
tasks = load_tasks()

# GUI layout
layout = [
    [sg.Text("Enter a Task:"), sg.InputText(key="task")],
    [sg.Button("Add"), sg.Button("Complete"), sg.Button("Delete"), sg.Button("Exit")],
    [sg.Listbox(values=tasks, size=(90, 10), key="task_list", enable_events=True)]
]

# Check if icon exists
icon_path = "pbpoorvi.ico"
icon = icon_path if os.path.exists(icon_path) else None

# Create window
window = sg.Window("To-Do App", layout, icon=icon)

# Event loop
while True:
    event, values = window.read()

    if event == sg.WINDOW_CLOSED or event == "Exit":
        break

    if event == "Add":
        new_task = values["task"].strip()
        if new_task:
            tasks.append(new_task)
            save_tasks(tasks)
            window["task_list"].update(tasks)
            window["task"].update("")

    elif event == "Complete":
        selected = values["task_list"]
        if selected:
            tasks.remove(selected[0])
            save_tasks(tasks)
            window["task_list"].update(tasks)

    elif event == "Delete":
        selected = values["task_list"]
        if selected:
            tasks.remove(selected[0])
            save_tasks(tasks)
            window["task_list"].update(tasks)

window.close()

