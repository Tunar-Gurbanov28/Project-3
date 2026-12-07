import tkinter as tk
from tkinter import messagebox
from data import load_students, save_students, get_average

def show_teacher_page(root, on_logout):
    for widget in root.winfo_children():
        widget.destroy()

    students = load_students()

    tk.Label(root, text="Кабинет преподавателя", font=("Arial", 16, "bold")).place(x=260, y=15)

    tk.Label(root, text="Имя нового студента:", font=("Arial", 11)).place(x=40, y=60)
    name_entry = tk.Entry(root, font=("Arial", 11), width=18)
    name_entry.place(x=205, y=60)

    def add_student():
        name = name_entry.get().strip()
        if name == "":
            messagebox.showerror("Ошибка", "Введите имя!")
            return

        login = name.lower()
        if login == "sama":
            messagebox.showerror("Ошибка", "Логин sama запрещён!")
            return

        for st in students:
            if st["login"] == login:
                messagebox.showerror("Ошибка", "Такой студент уже есть!")
                return

        new_student = {"name": name.capitalize(), "login": login, "grades": []}
        students.append(new_student)
        save_students(students)
        messagebox.showinfo("Готово", f"Добавлен: {name.capitalize()}\nЛогин: {login}\nПароль: 123{login}")
        show_teacher_page(root, on_logout)

    tk.Button(root, text="Добавить", font=("Arial", 10), command=add_student).place(x=370, y=57)

    tk.Label(root, text="Список студентов:", font=("Arial", 12, "bold")).place(x=40, y=105)

    y_pos = 135
    for i in range(len(students)):
        st = students[i]
        avg = get_average(st["grades"])
        info = f"{i + 1}. {st['name']}  |  Оценки: {st['grades']}  |  Средний: {avg}"
        tk.Label(root, text=info, font=("Arial", 11)).place(x=40, y=y_pos)
        y_pos = y_pos + 30

    tk.Label(root, text="№ студента:", font=("Arial", 11)).place(x=40, y=350)
    num_entry = tk.Entry(root, font=("Arial", 11), width=5)
    num_entry.place(x=135, y=350)

    tk.Label(root, text="Оценка (1-12):", font=("Arial", 11)).place(x=200, y=350)
    grade_entry = tk.Entry(root, font=("Arial", 11), width=5)
    grade_entry.place(x=315, y=350)

    def add_grade():
        num_text = num_entry.get().strip()
        grade_text = grade_entry.get().strip()

        if not num_text.isdigit() or not grade_text.isdigit():
            messagebox.showerror("Ошибка", "Введите номер и оценку числами!")
            return

        index = int(num_text) - 1
        grade = int(grade_text)

        if index < 0 or index >= len(students):
            messagebox.showerror("Ошибка", "Нет студента с таким номером!")
            return

        if grade < 1 or grade > 12:
            messagebox.showerror("Ошибка", "Оценка должна быть от 1 до 12!")
            return

        students[index]["grades"].append(grade)
        save_students(students)
        messagebox.showinfo("Готово", "Оценка добавлена!")
        show_teacher_page(root, on_logout)

    tk.Button(root, text="Поставить оценку", font=("Arial", 10), bg="#d0f0c0", command=add_grade).place(x=380, y=347)

    def delete_student():
        num_text = num_entry.get().strip()
        if not num_text.isdigit():
            messagebox.showerror("Ошибка", "Введите номер студента!")
            return

        index = int(num_text) - 1
        if index < 0 or index >= len(students):
            messagebox.showerror("Ошибка", "Нет студента с таким номером!")
            return

        students.pop(index)
        save_students(students)
        messagebox.showinfo("Готово", "Студент удалён!")
        show_teacher_page(root, on_logout)

    tk.Button(root, text="Удалить студента", font=("Arial", 10), fg="red", command=delete_student).place(x=520, y=347)

    tk.Button(root, text="Выйти", font=("Arial", 11), width=10, command=on_logout).place(x=40, y=430)



