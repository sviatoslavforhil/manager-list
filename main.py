import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.title("Менеджер списку справ")
window.geometry("400x400")

tasks = []

def add_task():
    task = task_entry.get()

    if task != "":
        tasks.append(task)
        update_listbox()
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Помилка", "Введіть завдання!")



def update_listbox():
    task_listbox.delete(0, tk.END)

    for task in tasks:
        task_listbox.insert(tk.END, task)

add_button = tk.Button(
    window,
    text="Додати завдання",
    command=add_task,
    width=20,
    bg="lightgreen"
)
add_button.pack(pady=5)



task_entry = tk.Entry(window, width=30, font=("Arial", 14))
task_entry.pack(pady=10)


task_listbox = tk.Listbox(window, width=40, height=15, font=("Arial", 12))
task_listbox.pack(pady=10)

window.mainloop()


