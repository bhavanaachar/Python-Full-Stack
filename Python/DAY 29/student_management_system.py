# DAY 29 OF PYTHON : STUDENT MANAGEMENT SYSTEM
# Concepts: dictionary, functions, loops, file handling (JSON)

import json
import os

FILE = "students.json"


def load():
    if os.path.exists(FILE):
        with open(FILE) as f:
            return json.load(f)
    return {}


def save(students):
    with open(FILE, "w") as f:
        json.dump(students, f, indent=2)


def add(students):
    roll = input("Roll no: ").strip()
    if not roll or roll in students:
        print("Roll no is empty or already exists.")
        return
    name = input("Name: ").strip()
    marks = input("Marks (0-100): ").strip()
    if not marks.isdecimal() or int(marks) > 100:
        print("Invalid marks.")
        return
    students[roll] = {"name": name, "marks": int(marks)}
    save(students)
    print("Student added.")


def view(students):
    if not students:
        print("No records found.")
    for roll, s in students.items():
        print(f"{roll} | {s['name']} | {s['marks']}")


def search(students):
    s = students.get(input("Roll no: ").strip())
    if s:
        print(f"{s['name']} | {s['marks']}")
    else:
        print("Student not found.")


def update(students):
    roll = input("Roll no: ").strip()
    if roll not in students:
        print("Student not found.")
        return
    marks = input("New marks (0-100): ").strip()
    if not marks.isdecimal() or int(marks) > 100:
        print("Invalid marks.")
        return
    students[roll]["marks"] = int(marks)
    save(students)
    print("Marks updated.")


def delete(students):
    if students.pop(input("Roll no: ").strip(), None):
        save(students)
        print("Student deleted.")
    else:
        print("Student not found.")


def main():
    students = load()
    actions = {"1": add, "2": view, "3": search, "4": update, "5": delete}
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1.Add  2.View  3.Search  4.Update  5.Delete  6.Exit")
        choice = input("Choice: ").strip()
        if choice == "6":
            print("Goodbye!")
            break
        if choice in actions:
            actions[choice](students)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()