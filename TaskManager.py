import tkinter as tk
from tkinter import messagebox


root = tk.Tk()
root.title("Task Manager")
root.geometry("700x500")

tasks = []
dark_mode_var = tk.BooleanVar(value=False)


def add_task(event=None):
    task = entry.get()

    if task.strip() == "":
        messagebox.showwarning("Warning", "Please enter a task.")
        return

    tasks.append(task)
    update_list()
    entry.delete(0, tk.END)

    status_label.config(text="Task added successfully!")

def delete_task(event=None):
    try:
        selected_index = listbox.curselection()[0]
        task_to_delete = tasks[selected_index]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete:\n'{task_to_delete}'?"
        )

        if confirm:
            tasks.pop(selected_index)
            update_list()
            status_label.config(text="Task deleted.")
            entry.focus()
        else:
            status_label.config(text="Deletion cancelled.")
            entry.focus()

    except:
        messagebox.showwarning("Warning", "Please select a task to delete.")

def update_list():
    listbox.delete(0, tk.END)
    for task in tasks:
        listbox.insert(tk.END, task)

def toggle_dark_mode():
    global dark_mode
    dark_mode = dark_mode_var.get()

    if dark_mode:
        bg_color = "#2E2E2E"
        fg_color = "white"
    else:
        bg_color = "white"
        fg_color = "black"

    root.config(bg=bg_color)
    frame.config(bg=bg_color)
    entry.config(bg=bg_color, fg=fg_color, insertbackground=fg_color)
    listbox.config(bg=bg_color, fg=fg_color)
    status_label.config(bg=bg_color, fg=fg_color)


frame = tk.Frame(root)
frame.pack(pady=10)

entry = tk.Entry(frame, width=25)
entry.grid(row=0, column=0, padx=5)

add_button = tk.Button(frame, text="Add Task", command=add_task)
add_button.grid(row=0, column=1)

listbox = tk.Listbox(root, width=40, height=15)
listbox.pack(pady=20)

delete_button = tk.Button(root, text="Delete Task", command=delete_task)
delete_button.pack()

dark_toggle = tk.Checkbutton(
    root,
    text="Dark Mode",
    variable=dark_mode_var,
    command=toggle_dark_mode,
    onvalue=True,
    offvalue=False
)
dark_toggle.pack(pady=10)

status_label = tk.Label(root, text="Welcome to Task Manager!")
status_label.pack(pady=5)


root.bind("<Return>", add_task)
root.bind("<Delete>", delete_task)
listbox.bind("<Delete>", delete_task)
root.after(100, entry.focus)

root.mainloop()