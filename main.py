employees = []

def add_employee():
    emp = {
        "id": int(input("ID: ")),
        "name": input("Name: "),
        "department": input("Department: "),
        "salary": int(input("Salary: "))
    }
    employees.append(emp)
    print("Employee Added")

def view_employees():
    for emp in employees:
        print(emp)

while True:
    print("\n1. Add Employee")
    print("2. View Employees")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        view_employees()
    elif choice == "3":
        break
