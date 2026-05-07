import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import simpledialog

task = ['Go to the gym', 'Buy groceries', 'Read a book']  # Sample tasks for testing
status_win = None


def statuscheck():
    global status_win
    
    # If the window already exists and is open, just clear it
    if status_win is not None and tk.Toplevel.winfo_exists(status_win):
        for widget in status_win.winfo_children():
            widget.destroy()
    else:
        # Otherwise, create the window for the first time
        status_win = tk.Toplevel(root)
        status_win.title("Updated Tasks")
        status_win.geometry("300x350+490+235")

    # Now, draw the content into the window (whether it's new or cleared)
    if task: 
        current_tasks = "\n".join(f"{index}. {i}" for index, i in enumerate(task, 1)) 
        tk.Label(status_win, text="Current Tasks:", font=("Arial", 11, "bold")).pack(pady=5)
        tk.Label(status_win, text=current_tasks, font=("Arial", 11)).pack(pady=5)
        
        # Action Buttons
        tk.Button(status_win, text="Add task", command=add_task).pack(pady=5, padx=20, fill="x")
        tk.Button(status_win, text="Delete task", command=delete_task).pack(pady=5, padx=20, fill="x")
        tk.Button(status_win, text="Close", command=status_win.destroy).pack(pady=5, padx=20, fill="x")

        
        
                
def save_and_close(entry_widget, popup_window):
    # 1. Get the text from the entry box
    new_task = entry_widget.get()
    
    # 2. Only add it if the user actually typed something
    if new_task.strip(): 
        task.append(new_task)

        statuscheck() 
    
    # 3. Close the popup window
    popup_window.destroy()



def add_task():
    current_win = tk.Toplevel(root)
    current_win.title("Add Tasks")
    current_win.geometry("300x270+490+235")

    current_tasks = "\n".join(f"{index}. {i}" for index, i in enumerate(task, 1)) if task else "No current tasks."
    tk.Label(current_win, text="Current Tasks:", font=("Arial", 12, "bold")).pack(pady=10)
    tk.Label(current_win, text=current_tasks, font=("Arial", 11)).pack(pady=5)

    tk.Label(current_win, text="Add New:").pack()
    entry = tk.Entry(current_win)
    entry.pack(pady=5)
    entry.bind("<Return>", lambda event: save_and_close(entry, current_win))
    tk.Button(current_win, text="Confirm", command=lambda: save_and_close(entry, current_win)).pack(pady=10)


def delete_task():
    if not task:
        messagebox.showinfo("Empty", "No tasks to delete.")
        return

    # 1. Setup the selection window
    delete_win = tk.Toplevel(root)
    delete_win.title("Select Tasks to Delete")
    delete_win.geometry("300x450+490+235")

    # 2. Scrollable Area for Checkboxes
    container = ttk.Frame(delete_win)
    container.pack(fill="both", expand=True, padx=10, pady=10)

    canvas = tk.Canvas(container)
    scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)

    scrollable_frame = ttk.Frame(canvas)

    scrollable_frame.bind( "<Configure>",lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)
    

    # 3. Create a list to store (Task_String, BooleanVar)
    check_vars = []

    for item in task:
        var = tk.BooleanVar(value=False)
        cb = tk.Checkbutton(scrollable_frame, text=item, variable=var, font=("Arial", 11))
        cb.pack(anchor="w", pady=2)
        check_vars.append((item, var))

    # 4. Delete Logic
    def perform_deletion():
        # Filter the original 'task' list
        # We only keep items where the corresponding variable is False
        to_keep = [t for t, var in check_vars if not var.get()]
        
        deleted_count = len(task) - len(to_keep)
        
        if deleted_count > 0:
            task.clear()
            task.extend(to_keep)
            messagebox.showinfo("Success", f"Deleted {deleted_count} task(s).")
            delete_win.destroy()
        else:
            messagebox.showwarning("Selection", "No tasks selected for deletion.")

    # 5. Bottom Buttons
    btn_frame = ttk.Frame(delete_win)
    btn_frame.pack(pady=10, fill="x")
    
    ttk.Button(btn_frame, text="Delete Selected", command=perform_deletion).pack(side="left", expand=True, padx=5, pady=5)
    ttk.Button(btn_frame, text="Cancel", command=delete_win.destroy).pack(side="left", expand=True, padx=5, pady=5)

def view_tasks():
    if tasks := task:  
        formatted_tasks = "\n".join(f"{index}. {i}" for index, i in enumerate(task, 1))
    else:
        formatted_tasks = "No tasks to display."
    messagebox.showinfo("Tasks List", formatted_tasks)


def _on_mousewheel(event):
    # For Windows/Mac: move the canvas view based on scroll delta
    canvas.yview_scroll(int(-1*(event.delta/120)), "units")

# 2. Bind the scroll event to the canvas
root = tk.Tk()
root.title("Tasks App")
root.geometry("280x260+490+235") 

canvas = tk.Canvas(root)
scrollbar = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
canvas.bind_all("<MouseWheel>", _on_mousewheel)    

scrollable_frame = ttk.Frame(canvas)

scrollable_frame.bind( "<Configure>",lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side="right", fill="y")
canvas.pack(side="right", fill="both", expand=True)

# 3. Add widgets directly to the scrollable_frame (No "Open Options" button)
tk.Label(scrollable_frame, text="What would you like to do today?", font=("Arial", 12, "bold")).pack(pady=10)
options = [
    ("Add new task", add_task),
    ("Delete task", delete_task),
    ("View tasks", view_tasks),
    ("Help", 'A'),
    ("About", 'B'),
    ("Exit", root.destroy)

]

style = ttk.Style()

# Create a custom style named 'TTask.TButton'
style.configure(
    "TTask.TButton", 
    font=("Arial", 11, "bold"), 
    foreground="black", 
    padding=10 ) 

# Manually create and pack each button
ttk.Button(scrollable_frame, text="Add new task", command=add_task, style= "TTask.TButton").pack(pady=5, padx=20, fill="x")
ttk.Button(scrollable_frame, text="Delete task", command=delete_task, style= "TTask.TButton").pack(pady=5, padx=20, fill="x")
ttk.Button(scrollable_frame, text="View tasks", command=view_tasks, style= "TTask.TButton").pack(pady=5, padx=20, fill="x")
ttk.Button(scrollable_frame, text='Help', command= lambda: messagebox.showinfo("Help","To add a task, click 'Add new task' and enter the task details. \nTo delete tasks, click 'Delete task', select the tasks you want to remove, and confirm. \nTo view all tasks, click 'View tasks'. For more information, click 'About'."), style= "TTask.TButton").pack(pady=5, padx=20, fill="x")
ttk.Button(scrollable_frame, text='About', command= lambda: messagebox.showinfo("About","This app helps you manage your daily tasks efficiently."), style= "TTask.TButton").pack(pady=5, padx=20, fill="x")
ttk.Button(scrollable_frame, text= "Exit", command=root.destroy, style= "TTask.TButton").pack(pady=5, padx=20, fill="x")

root.mainloop()