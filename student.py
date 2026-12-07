import tkinter as tk
from data import get_average

def show_student_page(root, student, on_logout):
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="Кабинет студента", font=("Arial", 18, "bold")).place(x=280, y=30)
    tk.Label(root, text="Студент: " + student["name"], font=("Arial", 14)).place(x=60, y=100)

    grades = student["grades"]

    if len(grades) == 0:
        grades_text = "Ваши оценки: оценок пока нет"
        avg_text = "Средний балл: —"
    else:
        text_grades = ""
        for i in range(len(grades)):
            text_grades = text_grades + str(grades[i])
            if i < len(grades) - 1:
                text_grades = text_grades + ", "

        grades_text = "Ваши оценки: " + text_grades
        avg_text = "Средний балл: " + str(get_average(grades))

    tk.Label(root, text=grades_text, font=("Arial", 13)).place(x=60, y=150)
    tk.Label(root, text=avg_text, font=("Arial", 13, "bold")).place(x=60, y=200)

    tk.Button(root, text="Выйти", font=("Arial", 12), width=12, command=on_logout).place(x=60, y=420)

