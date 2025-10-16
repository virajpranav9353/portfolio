
import tkinter as tk
from tkinter import messagebox, simpledialog

FILENAME = "VIRAJ_PRANAV_TODO_LIST"

def load_tasks():
    tasks = []
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                title, status = line.strip().split("::")
                tasks.append({"title": title, "done": status == "done"})
    except FileNotFoundError:
        pass
    return tasks

def save_tasks():
    with open(FILENAME, "w") as file:
        for task in tasks:
            status = "done" if task["done"] else "pending"
            file.write(f"{task['title']}::{status}\n")

def refresh_listbox():
    listbox.delete(0, tk.END)
    for i, task in enumerate(tasks):
        status = "✓" if task["done"] else "✗"
        listbox.insert(tk.END, f"{i+1}. {task['title']} [{status}]")

def add_task():
    title = simpledialog.askstring("New Task", "Enter task title:")
    if title:
        tasks.append({"title": title, "done": False})
        refresh_listbox()
        save_tasks()

def mark_done():
    try:
        index = listbox.curselection()[0]
        tasks[index]["done"] = True
        refresh_listbox()
        save_tasks()
    except IndexError:
        messagebox.showwarning("No selection", "Please select a task to mark as done.")

def delete_task():
    try:
        index = listbox.curselection()[0]
        del tasks[index]
        refresh_listbox()
        save_tasks()
    except IndexError:
        messagebox.showwarning("No selection", "Please select a task to delete.")

# Main GUI setup
tasks = load_tasks()

root = tk.Tk()
root.title("VIRAJ PRANAV daily tasks")

frame = tk.Frame(root)
frame.pack(pady=10)

listbox = tk.Listbox(frame, width=40, height=10, font=("Arial", 12))
listbox.pack()

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

add_btn = tk.Button(button_frame, text="Add Task", command=add_task)
add_btn.grid(row=0, column=0, padx=5)

done_btn = tk.Button(button_frame, text="Mark Done", command=mark_done)
done_btn.grid(row=0, column=1, padx=5)

delete_btn = tk.Button(button_frame, text="Delete Task", command=delete_task)
delete_btn.grid(row=0, column=2, padx=5)

refresh_listbox()
root.mainloop()




