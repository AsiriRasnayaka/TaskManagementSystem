from itertools import tee
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime
from database.database import add_category, get_categories,add_task, get_tasks, update_task, delete_task, complete_task, get_completed_tasks, get_pending_count, get_completed_count, get_category_count, search_tasks


class Dashboard:

    def __init__(self):

        self.window = tk.Tk()
        self.window.title("Task Management System")
        self.window.geometry("1000x600")
        self.window.resizable(False, False)
        self.window.configure(bg="#ecf0f1")

        self.create_sidebar()
        self.create_content()

        self.window.mainloop()

    def create_sidebar(self):

        sidebar = tk.Frame(
            self.window,
            bg="#2c3e50",
            width=220
        )

        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="Task Manager",
            bg="#2c3e50",
            fg="white",
            font=("Segoe UI", 18, "bold")
        ).pack(pady=25)

        buttons = [
            ("🏠 Dashboard", self.dashboard),
            ("➕ Add Task", self.add_task),
            ("📋 View Tasks", self.view_tasks),
            ("📂 Categories", self.categories),
            ("✔ Completed", self.completed),
            ("🚪 Logout", self.logout)
        ]

        for text, command in buttons:

            tk.Button(
                sidebar,
                text=text,
                command=command,
                width=20,
                height=2,
                bg="#34495e",
                fg="white",
                activebackground="#1abc9c",
                activeforeground="white",
                font=("Segoe UI", 10),
                bd=0
            ).pack(pady=6)

    def create_content(self):

        self.content = tk.Frame(
            self.window,
            bg="#ecf0f1"
        )

        self.content.pack(fill="both", expand=True)

        self.show_dashboard()

    def clear_content(self):

        for widget in self.content.winfo_children():
            widget.destroy()

    def show_dashboard(self):

        self.clear_content()

        tk.Label(
            self.content,
            text="Dashboard",
            font=("Segoe UI", 24, "bold"),
            bg="#ecf0f1",
            fg="#2c3e50"
        ).pack(pady=15)

        self.time_label = tk.Label(
            self.content,
            font=("Segoe UI", 12),
            bg="#ecf0f1",
            fg="#555555"
        )
        self.time_label.pack()

        self.update_clock()

        cards = tk.Frame(
            self.content,
            bg="#ecf0f1"
        )

        cards.pack(pady=40)

        data = [
            ("Pending Tasks", get_pending_count()),
            ("Completed Tasks", get_completed_count()),
            ("Categories", get_category_count())
        ]

        for title, value in data:

            card = tk.Frame(
                cards,
                bg="white",
                width=200,
                height=130,
                bd=2,
                relief="raised"
            )

            card.pack(side="left", padx=20)
            card.pack_propagate(False)

            tk.Label(
                card,
                text=title,
                font=("Segoe UI",13,"bold"),
                bg="white"
            ).pack(pady=15)

            tk.Label(
                card,
                text=str(value),
                font=("Segoe UI",34,"bold"),
                fg="#3498db",
                bg="white"
            ).pack()

    def update_clock(self):
        try:
            current_time = datetime.now().strftime(
                "%A, %d %B %Y   %I:%M:%S %p"
            )
            self.time_label.config(text=current_time)
            self.window.after(1000, self.update_clock)
        except tk.TclError:
            pass

    def dashboard(self):
        self.show_dashboard()

    def add_task(self):

        self.clear_content()

        tk.Label(
            self.content,
            text="Add Task Page",
            font=("Segoe UI", 20, "bold"),
            bg="#ecf0f1"
        ).pack(pady=40)

    def view_tasks(self):

        self.clear_content()

        tk.Label(
            self.content,
            text="View Tasks Page",
            font=("Segoe UI", 20, "bold"),
            bg="#ecf0f1"
        ).pack(pady=40)

    def categories(self):

        self.clear_content()

        tk.Label(
            self.content,
            text="Category Management",
            font=("Segoe UI", 20, "bold"),
            bg="#ecf0f1"
        ).pack(pady=20)

        entry = tk.Entry(
            self.content,
            width=30,
            font=("Segoe UI", 12)
        )
        entry.pack(pady=10)

        listbox = tk.Listbox(
            self.content,
            width=40,
            height=10,
            font=("Segoe UI", 11)
        )
        listbox.pack(pady=20)

        def load_categories():

            listbox.delete(0, tk.END)

            categories = get_categories()

            for category in categories:
                listbox.insert(tk.END, category[1])

        load_categories()

        def save_category():

            name = entry.get().strip()

            if name == "":
                messagebox.showerror(
                    "Error",
                    "Category name cannot be empty."
                )
                return

            success = add_category(name)

            if success:
                messagebox.showinfo(
                    "Success",
                    "Category added successfully."
                )
                entry.delete(0, tk.END)
                load_categories()

            else:
                messagebox.showerror(
                    "Error",
                    "Category already exists."
                )

        tk.Button(
            self.content,
            text="Add Category",
            command=save_category,
            bg="#3498db",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=18
            
        ).pack()


    def add_task(self):

        self.clear_content()

        tk.Label(
            self.content,
            text="Add New Task",
            font=("Segoe UI", 20, "bold"),
            bg="#ecf0f1"
        ).pack(pady=20)

        # Title
        tk.Label(self.content, text="Title", bg="#ecf0f1").pack()

        title_entry = tk.Entry(
            self.content,
            width=40,
            font=("Segoe UI", 11)
        )
        title_entry.pack(pady=5)

        # Description
        tk.Label(self.content, text="Description", bg="#ecf0f1").pack()

        description_entry = tk.Entry(
            self.content,
            width=40,
            font=("Segoe UI", 11)
        )
        description_entry.pack(pady=5)

    # Category
        tk.Label(self.content, text="Category", bg="#ecf0f1").pack()

        category_var = tk.StringVar()

        categories = [c[1] for c in get_categories()]

        if categories:
            category_var.set(categories[0])

        category_menu = tk.OptionMenu(
            self.content,
            category_var,
            *categories
        )

        category_menu.pack(pady=5)

    # Priority
        tk.Label(self.content, text="Priority", bg="#ecf0f1").pack()

        priority_var = tk.StringVar(value="Medium")

        priority_menu = tk.OptionMenu(
            self.content,
            priority_var,
                "Low",
                "Medium",
                "High"
            )

        priority_menu.pack(pady=5)

    # Due Date
        tk.Label(self.content, text="Due Date", bg="#ecf0f1").pack()

        due_entry = tk.Entry(
            self.content,
            width=30
        )
        due_entry.pack(pady=5)

        def save():

            if title_entry.get().strip()=="":

                messagebox.showerror(
                    "Error",
                    "Task title is required."
                )

                return

            if description_entry.get().strip()=="":

                messagebox.showerror(
                    "Error",
                    "Description is required."
                )

                return

            if due_entry.get().strip()=="":

                messagebox.showerror(
                    "Error",
                    "Due Date is required."
            )

                return

            add_task(
                title_entry.get(),
                description_entry.get(),
                category_var.get(),
                priority_var.get(),
                due_entry.get()
            )

            messagebox.showinfo(
                "Success",
                "Task Added Successfully!"
            )

            title_entry.delete(0, tk.END)
            description_entry.delete(0, tk.END)
            due_entry.delete(0, tk.END)

        tk.Button(
            self.content,
            text="Save Task",
            command=save,
            bg="#27ae60",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=18
        ).pack(pady=20)

    def view_tasks(self):

        self.clear_content()

        tk.Label(
            self.content,
            text="View Tasks",
            font=("Segoe UI",20,"bold"),
            bg="#ecf0f1"
        ).pack(pady=10)

        columns = (
            "ID",
            "Title",
            "Description",
            "Category",
            "Priority",
            "Due Date",
            "Status"
        )

        self.tree = ttk.Treeview(
            self.content,
            columns=columns,
            show="headings",
            height=12
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=110)

        self.tree.column("Description", width=180)
        self.tree.column("Title", width=150)

        self.tree.pack(pady=10)

        button_frame = tk.Frame(self.content, bg="#ecf0f1")
        button_frame.pack(pady=10)

        tk.Button(
            button_frame,
            text="Edit Task",
            bg="#3498db",
            fg="white",
            width=15,
            command=self.edit_selected
        ).pack(side="left", padx=10)

        tk.Button(
            button_frame,
            text="Delete Task",
            bg="#e74c3c",
            fg="white",
            width=15,
            command=self.delete_selected
        ).pack(side="left")

        tk.Button(
        button_frame,
            text="Complete Task",
            bg="#27ae60",
            fg="white",
            width=15,
            command=self.complete_selected
        ).pack(side="left", padx=10)

        self.load_tasks()

    def load_tasks(self):

        self.tree.delete(*self.tree.get_children())

        for task in get_tasks():
            self.tree.insert("", tk.END, values=task)

    def edit_selected(self):

        selected = self.tree.focus()

        if not selected:
            messagebox.showerror(
                "Error",
                "Select a task first."
            )
            return

        values = self.tree.item(selected)["values"]

        edit = tk.Toplevel(self.window)
        edit.title("Edit Task")
        edit.geometry("400x450")

        tk.Label(edit, text="Title").pack()

        title = tk.Entry(edit, width=35)
        title.insert(0, values[1])
        title.pack()

        tk.Label(edit, text="Description").pack()

        description = tk.Entry(edit, width=35)
        description.insert(0, values[2])
        description.pack()

        tk.Label(edit, text="Category").pack()

        category = tk.Entry(edit, width=35)
        category.insert(0, values[3])
        category.pack()

        tk.Label(edit, text="Priority").pack()

        priority = tk.Entry(edit, width=35)
        priority.insert(0, values[4])
        priority.pack()

        tk.Label(edit, text="Due Date").pack()

        due = tk.Entry(edit, width=35)
        due.insert(0, values[5])
        due.pack()

        def save_changes():

            update_task(
                values[0],
                title.get(),
                description.get(),
                category.get(),
                priority.get(),
                due.get()
            )

            messagebox.showinfo(
                "Success",
                "Task Updated Successfully"
            )

            edit.destroy()

            self.load_tasks()

        tk.Button(
            edit,
            text="Save Changes",
            bg="green",
            fg="white",
            command=save_changes
        ).pack(pady=20)

    def delete_selected(self):

        selected = self.tree.focus()

        if not selected:
            messagebox.showerror(
                "Error",
                "Select a task first."
            )
            return

        values = self.tree.item(selected)["values"]

        answer = messagebox.askyesno(
            "Delete",
            "Delete this task?"
        )

        if answer:

            delete_task(values[0])

            self.load_tasks()

    def complete_selected(self):

        selected = self.tree.focus()

        if not selected:
            messagebox.showerror(
                "Error",
                "Select a task first."
            )
            return

        values = self.tree.item(selected)["values"]

        complete_task(values[0])

        messagebox.showinfo(
            "Completed",
            "Task marked as completed."
        )

        self.load_tasks()

    def completed(self):

        self.clear_content()

        tk.Label(
            self.content,
            text="Completed Tasks",
            font=("Segoe UI",20,"bold"),
            bg="#ecf0f1"
        ).pack(pady=20)

        columns = (
            "ID",
            "Title",
            "Description",
            "Category",
            "Priority",
            "Due Date"
        )

        tree = ttk.Treeview(
            self.content,
            columns=columns,
            show="headings",
            height=15
        )

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120)

        tree.column("Description", width=180)
        tree.column("Title", width=160)

        tree.pack(fill="both", expand=True, padx=20, pady=20)

        tasks = get_completed_tasks()

        for task in tasks:
            tree.insert(
                "",
                tk.END,
                values=(
                    task[0],
                    task[1],
                    task[2],
                    task[3],
                    task[4],
                    task[5]
                )
            )

    def logout(self):

        answer = messagebox.askyesno(
            "Logout",
            "Do you want to logout?"
        )

        if answer:
            self.window.destroy()