import tkinter as tk
from tkinter import messagebox, ttk
import os

# GUI Setup
root = tk.Tk()
title = ttk.Label(
    root,
    text="📝 Impact Nexus.net",
    font=("Segoe UI", 18, "bold"),
    foreground="white",
    background="grey"
)
title.pack(pady=15)



root.geometry("700x570")   # default size
root.minsize(600, 400)  
root.configure(background="grey")



frame = ttk.Frame(root)
frame.pack(pady=5)





style = ttk.Style()
style.configure("TButton", padding=6, font=("Segoe UI", 10))




# File to store tasks
TASKS_FILE = "tasks.txt"

# Task list
tasks = []

# Functions
def load_tasks():
    """Load tasks from a text file"""
    global tasks
    tasks.clear()
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            tasks = [line.strip() for line in f if line.strip()]
    view_list()

def save_tasks():
    """Save tasks to a text file"""
    with open(TASKS_FILE, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def view_list():
    """Display tasks in the listbox"""
    listbox.delete(0, tk.END)
    if not tasks:
        listbox.insert(tk.END, "No task yet")
    else:
        for i, task in enumerate(tasks, start=1):
            listbox.insert(tk.END, f"{i}. {task}")

def add_task(event=None):  # event for Enter key
    """Add a new task"""
    task = entry.get().strip()
    if task:
        tasks.append(task)
        save_tasks()
        entry.delete(0, tk.END)
        view_list()
        messagebox.showinfo("Task Added", f"Your task '{task}' has been added.")
    else:
        messagebox.showwarning("Warning", "Task cannot be empty!")

def remove_task():
    """Remove the selected task"""
    try:
        selected = listbox.curselection()[0]
        task = tasks.pop(selected)
        save_tasks()
        view_list()
        messagebox.showinfo("Task Removed", f"Task '{task}' has been removed.")
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to remove.")

def exit_app():
    """Exit the application"""
    root.destroy()



frame = ttk.Frame(root, padding=10)   # add padding around the frame
frame.pack(pady=5, fill="x")          # expand frame across window width

# Use clam theme to allow background styling
style = ttk.Style()
style.theme_use("clam")

# Custom style for Entry
style.configure(
    "Custom.TEntry",
    padding=6,
    foreground="#333333",       # Dark gray text (easy to read)
    fieldbackground="#EBEEE6",  # White background for clarity
    bordercolor="#4CAF50",      # Green border (matches Add button)
    lightcolor="#4CAF50",       # Highlight border on focus
    borderwidth=3,
    
)

# Entry widget with style
entry = ttk.Entry(frame, width=50, style="Custom.TEntry")
entry.grid(row=0, column=0, padx=(0, 10), pady=5, sticky="ew")

# Define a custom style for the Add button
# Use a theme that supports custom colors
style = ttk.Style()
style.theme_use("clam")  # ensures background colors show


# Create a menu bar
# Menu bar (top)
menu_bar = tk.Menu(root, bg="#4CAF50", fg="black", activeforeground="green", font=("Arial", 20, "bold"))
root.config(menu=menu_bar)

# File dropdown menu
file_menu = tk.Menu(menu_bar, tearoff=0,
                    bg="#20201C",           # consistent green background
                    fg="white",
                    activebackground="#0ECE0E",  # darker green on hover
                    activeforeground="white",
                    font=("Arial", 10))
menu_bar.add_cascade(label="File", menu=file_menu)

# Add menu items
file_menu.add_command(label="Add Task", command=add_task)
file_menu.add_command(label="View List", command=view_list)
file_menu.add_command(label="Remove Task", command=remove_task)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_app)






# Custom style for green Add button
style.configure(
    "Add.TButton",
    font=("Arial", 10, "bold"),
    foreground="white",
    background="#07610A",     # main green
    padding=6
)
style.map(
    "Add.TButton",
    background=[
        ("active", "#45A049"),  # darker green on hover/click
        ("disabled", "#A5D6A7") # pale green if disabled
    ]
)

# Add button with style
add_button = ttk.Button(frame, text="Add Task", command=add_task, style="Add.TButton")
add_button.grid(row=0, column=1, padx=5, pady=5, sticky="w")

# Add Enter key binding
entry.bind("<Return>", add_task)

# Listbox with Scrollbar
list_frame = ttk.Frame(root, padding=10)
list_frame.pack(pady=10, fill="both", expand=True)

scrollbar = ttk.Scrollbar(list_frame, orient="vertical")

listbox = tk.Listbox(
    list_frame,
    width=50,
    height=12,
    yscrollcommand=scrollbar.set,
    font=("Arial", 15),        # cleaner font
    selectbackground="#044B0D", # soft highlight color
    relief="solid",            # border style
    borderwidth=1
)

scrollbar.config(command=listbox.yview)

# Layout
listbox.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")
btn_frame = ttk.Frame(root, padding=10)
btn_frame.pack(pady=10, fill="x")   # stretch across width for balance

# Configure grid columns to spread evenly
btn_frame.columnconfigure((0, 1, 2), weight=1)

# Custom style for View button (blue)
style.configure(
    "View.TButton",
    font=("Arial", 10, "bold"),
    foreground="white",
    background="#2196F3",   # Professional blue
    padding=6
)
style.map(
    "View.TButton",
    background=[
        ("active", "#1976D2"),   # Darker blue when pressed/hovered
        ("disabled", "#90CAF9")  # Light blue when disabled
    ]
)

# View button with style
view_button = ttk.Button(btn_frame, text="View List", command=view_list, style="View.TButton")
view_button.grid(row=0, column=0, padx=10, pady=5, sticky="ew")





remove_button = tk.Button(
    btn_frame,
    text="Remove Task",
    command=remove_task,
    bg="Gold",           # professional bright red
    fg="black",  
    activebackground="black",  # darker red on click/hover
    activeforeground="grey",
    font=("Arial", 10, "bold"),
    relief="raised",         # subtle 3D effect
    bd=2                     # border width
)
remove_button.grid(row=0, column=1, padx=10, pady=5, sticky="ew")

# Custom style for Exit button (red)
style.configure(
    "Exit.TButton",
    font=("Arial", 10, "bold"),
    foreground="white",
    background="#d32f2f",     # Professional red
    padding=6
)


exit_button = tk.Button(
    btn_frame,
    text="Exit",
    command=exit_app,
    bg="#d32f2f",       # deep red
    fg="white",
    activebackground="#b71c1c",
    font=("Arial", 10, "bold"),
    relief="raised",
    bd=2
)
exit_button.grid(row=0, column=2, padx=10, pady=5, sticky="ew")
# Load tasks on start
load_tasks()

# Run app
root.mainloop()