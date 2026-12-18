# Person Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Employee Class
class Employee(Person):
    def __init__(self, name, age, emp_id, salary):
        super().__init__(name, age)
        self.emp_id = emp_id
        self.salary = float(salary)

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.emp_id)
        print("Salary: $", self.salary, sep="")


# Manager Class
class Manager(Employee):
    def __init__(self, name, age, emp_id, salary, department):
        super().__init__(name, age, emp_id, salary)
        self.department = department

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.emp_id)
        print("Salary: $", self.salary, sep="")
        print("Department:", self.department)


# Developer Class
class Developer(Employee):
    def __init__(self, name, age, emp_id, salary, programming_language):
        super().__init__(name, age, emp_id, salary)
        self.programming_language = programming_language

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.emp_id)
        print("Salary: $", self.salary, sep="")
        print("Programming Language:", self.programming_language)


# Main Program
person = None
employee = None
manager = None

while True:

    print("\n--- Python OOP Project: Employee Management System ---")
    print("\nChoose an operation:")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        name = input("\nEnter Name: ")
        age = int(input("Enter Age: "))

        person = Person(name, age)

        print("\nPerson created with name:", name, "and age:", age, ".")

    elif choice == "2":
        name = input("\nEnter Name: ")
        age = int(input("Enter Age: "))
        emp_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))

        employee = Employee(name, age, emp_id, salary)

        print("\nEmployee created with name:", name,
              ", age:", age,
              ", ID:", emp_id,
              ", and salary: $", salary, ".", sep="")

    elif choice == "3":
        name = input("\nEnter Name: ")
        age = int(input("Enter Age: "))
        emp_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))
        department = input("Enter Department: ")

        manager = Manager(name, age, emp_id, salary, department)

        print("\nManager created with name:", name,
              ", age:", age,
              ", ID:", emp_id,
              ", salary: $", salary,
              ", and department:", department, ".", sep="")

    elif choice == "4":
        print("\nChoose details to show:")
        print("1. Person")
        print("2. Employee")
        print("3. Manager")

        sub = input("Enter your choice: ")

        if sub == "1":
            if person is not None:
                print("\nPerson Details:")
                person.display()
            else:
                print("Person Details Not Found!")

        elif sub == "2":
            if employee is not None:
                print("\nEmployee Details:")
                employee.display()
            else:
                print("Employee Details Not Found!")

        elif sub == "3":
            if manager is not None:
                print("\nManager Details:")
                manager.display()
            else:
                print("Manager Details Not Found!")

        else:
            print("Invalid Choice!")

    elif choice == "5":
        print("\nExiting the system. All resources have been freed.")
        print("\nGoodbye!")
        break

    else:
        print("Invalid Choice!")