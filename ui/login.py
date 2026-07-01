import tkinter as tk
from tkinter import messagebox

from database.database import check_login
from ui.dashboard import Dashboard


class Login:

    def __init__(self):

        self.window = tk.Tk()

        self.window.title("Task Management System")

        self.window.geometry("450x420")

        self.window.configure(bg="#f4f7fc")

        tk.Label(
            self.window,
            text="Task Management System",
            font=("Segoe UI", 20, "bold"),
            bg="#f4f7fc",
            fg="#1f4e79"
        ).pack(pady=25)

        tk.Label(
            self.window,
            text="Username",
            bg="#f4f7fc",
            font=("Segoe UI", 11)
        ).pack()

        self.username = tk.Entry(
            self.window,
            width=30,
            font=("Segoe UI", 11)
        )

        self.username.pack(pady=8)

        tk.Label(
            self.window,
            text="Password",
            bg="#f4f7fc",
            font=("Segoe UI", 11)
        ).pack()

        self.password = tk.Entry(
            self.window,
            show="*",
            width=30,
            font=("Segoe UI", 11)
        )

        self.password.pack(pady=8)

        tk.Button(
            self.window,
            text="Login",
            bg="#1f4e79",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=15,
            command=self.login
        ).pack(pady=25)

        self.window.mainloop()

    def login(self):

        username = self.username.get()

        password = self.password.get()

        if username == "" or password == "":
            messagebox.showerror("Error", "Please enter username and password")
            return

        user = check_login(username, password)

        if user:
            self.window.destroy()
            Dashboard()

        else:
            messagebox.showerror("Login Failed", "Invalid Username or Password")