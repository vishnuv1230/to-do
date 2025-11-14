import os
import tkinter as tk
from tkinter import messagebox

def load_tasks():
    if os.path.exists('tasks.txt'):
        with open('tasks.txt', 'r') as file:
            tasks = [line.strip() for line in file.readlines()]
        return tasks
    return []


def save_tasks(tasks):
    with open('tasks.txt', 'w') as file:
        for task in tasks:
            file.write(f"{task}\n")


def add_task():
    task = entry_task.get()
    if task:
        tasks.append(f"Incomplete: {task}")
        save_tasks(tasks)
        entry_task.delete(0, tk.END)
        update_task_list()
    else:
        messagebox.showwarning("Input Error", "Task description cannot be empty!")


def mark_task_complete():
    try:
        selected_task_index = listbox.curselection()[0]
        task = listbox.get(selected_task_index)
        updated_task = task.replace("Incomplete", "Completed")
        tasks[selected_task_index] = updated_task
        save_tasks(tasks)
        update_task_list()
    except IndexError:
        messagebox.showwarning("Selection Error", "Please select a task to mark as complete.")

def delete_task():
    try:
        selected_task_index = listbox.curselection()[0]
        tasks.pop(selected_task_index)
        save_tasks(tasks)
        update_task_list()
    except IndexError:
        messagebox.showwarning("Selection Error", "Please select a task to delete.")


def update_task_list():
    listbox.delete(0, tk.END)
    for task in tasks:
        listbox.insert(tk.END, task)


root = tk.Tk()
root.title("Task Management App")


tasks = load_tasks()

frame_input = tk.Frame(root)
frame_input.pack(pady=10)

entry_task = tk.Entry(frame_input, width=30)
entry_task.pack(side=tk.LEFT, padx=10)

btn_add_task = tk.Button(frame_input, text="Add Task", command=add_task)
btn_add_task.pack(side=tk.LEFT)


listbox = tk.Listbox(root, width=50, height=10, selectmode=tk.SINGLE)
listbox.pack(pady=10)

frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

btn_mark_complete = tk.Button(frame_buttons, text="Mark Complete", command=mark_task_complete)
btn_mark_complete.pack(side=tk.LEFT, padx=10)

btn_delete_task = tk.Button(frame_buttons, text="Delete Task", command=delete_task)
btn_delete_task.pack(side=tk.LEFT, padx=10)


update_task_list()


root.mainloop()

