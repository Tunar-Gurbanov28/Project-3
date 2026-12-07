import json
import os

FILE_NAME = "students.json"

def load_students():
    if not os.path.exists(FILE_NAME):
        start_list = [{"name": "Alex", "login": "alex", "grades": [12]},
            {"name": "Omar", "login": "omar", "grades": [8, 10]}]
        save_students(start_list)
        return start_list

    f = open(FILE_NAME, "r", encoding="utf-8")
    data = json.load(f)
    f.close()
    return data

def save_students(students):
    f = open(FILE_NAME, "w", encoding="utf-8")
    json.dump(students, f, ensure_ascii=False, indent=4)
    f.close()

def get_average(grades):
    if len(grades) == 0:
        return 0
    total = sum(grades)
    count = len(grades)
    return round(total / count, 2)

