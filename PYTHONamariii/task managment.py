from tkinter import *
from tkinter import messagebox
from datetime import date, datetime
from tkcalendar import Calendar
import os

TASKS_FILE = 'tasks.txt'

root = Tk()
root.title('Task Management')
root.config(bg='#223441')
root.resizable(width=False, height=False)

left_frame = Frame(root, bg='#223441', width=400, height=500)
right_frame = Frame(root, bg='#223441', width=400, height=500)

left_frame.grid(row=0, column=0, pady=20, padx=20)
right_frame.grid(row=0, column=1, pady=20, padx=20)

lb = Listbox(
    left_frame,
    width=25,
    height=25,
    borderwidth=0,
    selectmode=SINGLE,
    font=('Times', 18),
    bd=0,
    fg='#464646',
    highlightthickness=0,
    selectbackground='#a6a6a6',
    activestyle="none"
)
lb.grid(row=0, column=0)

input_field = Entry(right_frame, font=('Times', 15))
input_field.grid(row=0, column=0, sticky=W, pady=5)

cal = Calendar(right_frame, selectmode='day')
cal.grid(row=1, column=0, sticky=W, pady=5)


def newTask():
    task_name = input_field.get().strip()
    if task_name == "":
        messagebox.showwarning("Warning", "Please enter a task.")
        return

    task_date = cal.get_date()          # e.g. "11/18/26"
    lb.insert(END, f"{task_name} - {task_date}")
    input_field.delete(0, END)

    exists = os.path.exists(TASKS_FILE) and os.path.getsize(TASKS_FILE) > 0
    with open(TASKS_FILE, 'a') as file:
        if exists:
            file.write('\n')
        file.write(f"{task_name},{task_date}")


def deleteTask():
    selection = lb.curselection()
    if not selection:
        messagebox.showwarning("Warning", "Please select a task to delete.")
        return

    index = selection[0]
    lb.delete(index)

    with open(TASKS_FILE, 'r') as input_file:
        lines = input_file.readlines()

    if 0 <= index < len(lines):
        del lines[index]

    with open('temp.txt', 'w') as output:
        output.writelines(lines)

    os.replace('temp.txt', TASKS_FILE)


def getTasks():
    list_tasks = []
    if not os.path.exists(TASKS_FILE):
        return list_tasks

    with open(TASKS_FILE) as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            parts = line.split(',')
            if len(parts) != 2:
                continue
            task_name, task_date = parts
            task_date = datetime.strptime(task_date, '%m/%d/%y').date()
            list_tasks.append([task_name, task_date])
    return list_tasks


# Buttons
Button(right_frame, text='Add Task', command=newTask,
       font=('Times', 14)).grid(row=2, column=0, sticky=W, pady=5)
Button(right_frame, text='Delete Task', command=deleteTask,
       font=('Times', 14)).grid(row=3, column=0, sticky=W, pady=5)

# Load existing tasks on startup
for name, d in getTasks():
    lb.insert(END, f"{name} - {d.strftime('%m/%d/%y')}")

root.mainloop()
