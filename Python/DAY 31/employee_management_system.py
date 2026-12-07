# Easy Employee Management System
employees = []


def add_employee():
    emp_id = input("Enter ID: ")
    for emp in employees:
        if emp["id"] == emp_id:
            print("ID already exists!")
            return
    name = input("Enter name: ")
    department = input("Enter department: ")
    salary = float(input("Enter salary: "))
    employees.append({"id": emp_id, "name": name,
                      "department": department, "salary": salary})
    print("Employee added!")


def view_employees():
    if len(employees) == 0:
        print("No employees yet.")
        return
    print("\nID    Name        Department    Salary")
    print("-" * 40)
    for emp in employees:
        print(emp["id"], "  ", emp["name"], "  ", emp["department"], "  ", emp["salary"])


def search_employee():
    emp_id = input("Enter ID to search: ")
    for emp in employees:
        if emp["id"] == emp_id:
            print("Found:", emp["name"], "|", emp["department"], "|", emp["salary"])
            return
    print("Employee not found.")


def update_salary():
    emp_id = input("Enter ID to update: ")
    for emp in employees:
        if emp["id"] == emp_id:
            emp["salary"] = float(input("Enter new salary: "))
            print("Salary updated!")
            return
    print("Employee not found.")


def delete_employee():
    emp_id = input("Enter ID to delete: ")
    for emp in employees:
        if emp["id"] == emp_id:
            employees.remove(emp)
            print("Employee deleted!")
            return
    print("Employee not found.")


while True:
    print("\n--- EMPLOYEE MANAGEMENT ---")
    print("1. Add  2. View  3. Search  4. Update Salary  5. Delete  6. Exit")
    choice = input("Choose: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        view_employees()
    elif choice == "3":
        search_employee()
    elif choice == "4":
        update_salary()
    elif choice == "5":
        delete_employee()
    elif choice == "6":
        print("Bye!")
        break
    else:
        print("Invalid choice!")