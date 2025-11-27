import json
import os
class Student():
    def __init__(self, name, roll_number, grade):
        self._name = name
        self._roll_number = roll_number
        self._grade = grade
    @property
    def name(self):
        return self._name
    @property
    def roll_number(self):
        return self._roll_number
    @property
    def grade(self):
        return self._grade
    @grade.setter
    def grade(self, new_grade):
        self._grade = new_grade
    def info(self):
        return f'Name: {self.name}, Roll Number: {self.roll_number}, Grade: {self.grade}'
    def t_dict(self):
        return {"name": self.name, "roll_number": self.roll_number, "grade": self.grade}


file_name = "students.json"


def load_students():
    if not os.path.exists(file_name):
        return []

    with open(file_name, "r", encoding="utf-8") as f:
        data = json.load(f)

    loaded_students = []
    for d in data:
        student = Student(d["name"], d["roll_number"], d["grade"])
        loaded_students.append(student)

    return loaded_students
def save_students(students):
    data = []
    for s in students:
        data.append(s.t_dict())
    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
def add_student():
    print("Add Student")
    while True:
        name = input("Enter student's name: ").strip()
        if name == "" or not name.replace(" ", "").isalpha():
            print("Name must contain only letters and cannot be empty.")
        else:
            break
    while True:
        roll_in = input("Enter roll number: ").strip()
        if not roll_in.isdigit():
            print("Roll number must be a number.")
            continue
        roll = int(roll_in)

        students = load_students()
        duplicate = False
        for s in students:
            if s.roll_number == roll:
                duplicate = True
                break
        if duplicate:
            print("student with this roll number already exists.")
            continue
        break
    while True:
        grade = input("Enter student's grade [A-F]: ")
        if grade not in ["A", "B", "C", "D", "E", "F"]:
            print("Grade must be between A and F.")
        else:
            break
    
    new_student = Student(name,roll,grade)
    students.append(new_student)
    save_students(students)
    print("Student added successfully!")
def view_students():
    students = load_students()
    print("All Students: ")
    if not students:
        print("No students found.")
        return
    for s in students:
        print(s.info())

def search_student():
    students = load_students()
    print("Search Student")
    roll_input = input("Enter roll number: ").strip()
    if not roll_input.isdigit():
        print("Roll number must be a number.")
        return
    roll = int(roll_input)

    for s in students:
        if s.roll_number == roll:
            print("Student found:")
            print(s.info())
            return
    print("Student not found.")

def update_grade():
    students = load_students()
    print("Update Student Grade")
    roll_input = input("Enter roll number: ").strip()
    if not roll_input.isdigit():
        print("Roll number must be a number.")
        return
    roll = int(roll_input)

    for s in students:
        if s.roll_number == roll:
            while True:
                new_grade = input("Enter new grade [A-F]: ").strip().upper()
                if new_grade not in ["A", "B", "C", "D", "E", "F"]:
                    print("Grade must be between A and F.")
                else:
                    s.grade = new_grade
                    save_students(students)
                    print("Grade updated.")
                    return
    print("Student not found.")

def menu():
    while True:
        print('='*35)
        print("Student Management System")
        print('='*35)
        print("1. Add New Student")
        print('-'*35)
        print("2. View All Students")
        print('-'*35)
        print("3. Search Student by Roll Number")
        print('-'*35)
        print("4. Update Student Grade")
        print('-'*35)
        print("5. Exit")
        print('='*35)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_grade()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("ERROR: Invalid option! Please enter 1-5.")


if __name__ == "__main__":
    menu()