from tkinter import *

# MAIN WINDOW
root = Tk()
root.title("✨ Aesthetic To-Do List")
root.geometry("400x500")
root.config(bg="#1e1e2f")

tasks = []

# TITLE
title = Label(
    root,
    text="🌸 TO-DO LIST 🌸",
    font=("Poppins", 20, "bold"),
    bg="#1e1e2f",
    fg="white"
)
title.pack(pady=20)

# INPUT BOX
task_entry = Entry(
    root,
    font=("Poppins", 14),
    width=25,
    bg="#2b2b40",
    fg="white",
    insertbackground="white",
    relief=FLAT
)
task_entry.pack(pady=10, ipady=8)

# TASK LIST
task_listbox = Listbox(
    root,
    font=("Poppins", 12),
    width=35,
    height=12,
    bg="#2b2b40",
    fg="white",
    selectbackground="#ff69b4",
    relief=FLAT
)
task_listbox.pack(pady=20)

# ADD TASK FUNCTION
def add_task():
    task = task_entry.get()

    if task != "":
        tasks.append(task)
        task_listbox.insert(END, "✨ " + task)
        task_entry.delete(0, END)

# DELETE TASK FUNCTION
def delete_task():
    selected_task = task_listbox.curselection()

    if selected_task:
        task_listbox.delete(selected_task)

# ADD BUTTON
add_button = Button(
    root,
    text="➕ Add Task",
    font=("Poppins", 12, "bold"),
    bg="#ff69b4",
    fg="white",
    relief=FLAT,
    padx=10,
    pady=5,
    command=add_task
)
add_button.pack(pady=10)

# DELETE BUTTON
delete_button = Button(
    root,
    text="🗑 Delete Task",
    font=("Poppins", 12, "bold"),
    bg="#ff4d6d",
    fg="white",
    relief=FLAT,
    padx=10,
    pady=5,
    command=delete_task
)
delete_button.pack()

# RUN APP
root.mainloop()