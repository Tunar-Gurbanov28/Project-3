import tkinter as tk
from tkinter import messagebox
from data import load_students
from teacher import show_teacher_page
from student import show_student_page

root = tk.Tk()
root.title("Электронный журнал")
root.geometry("800x500")
root.resizable(False, False)

def show_login_page():
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="Электронный журнал", font=("Arial", 20, "bold")).place(x=265, y=70)

    tk.Label(root, text="Логин:", font=("Arial", 13)).place(x=240, y=160)
    login_entry = tk.Entry(root, font=("Arial", 13), width=22)
    login_entry.place(x=330, y=160)

    tk.Label(root, text="Пароль:", font=("Arial", 13)).place(x=240, y=210)
    pass_entry = tk.Entry(root, font=("Arial", 13), width=22, show="*")
    pass_entry.place(x=330, y=210)

    def check_login():
        login = login_entry.get().strip()
        password = pass_entry.get().strip()

        if login == "sama" and password == "teacher2017":
            show_teacher_page(root, show_login_page)
            return

        students = load_students()
        for st in students:
            if st["login"] == login and password == "123" + login:
                show_student_page(root, st, show_login_page)
                return

        messagebox.showerror("Ошибка", "Неверный логин или пароль!")

    tk.Button(root, text="Войти", font=("Arial", 13, "bold"), width=15, command=check_login).place(x=320, y=275)

load_students()
show_login_page()
root.mainloop()
