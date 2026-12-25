"""Add, view, search, and delete student records (stored in memory)."""

students = {}

def add_student():
    student_id = input("Student ID: ").strip()
    if not student_id:
        print("ID cannot be empty.")
        return
    if student_id in students:
        print("That ID already exists.")
        return
    name = input("Student name: ").strip()
    course = input("Course: ").strip()
    students[student_id] = {"name": name, "course": course}
    print("Student added.")

def view_students():
    if not students:
        print("No student records yet.")
        return
    for student_id, details in students.items():
        print(f"{student_id}: {details['name']} | {details['course']}")

def search_student():
    student_id = input("Enter Student ID: ").strip()
    student = students.get(student_id)
    print(student if student else "Student not found.")

def delete_student():
    student_id = input("Enter Student ID to delete: ").strip()
    if students.pop(student_id, None) is not None:
        print("Student deleted.")
    else:
        print("Student not found.")

def main():
    while True:
        print("\n1.Add  2.View  3.Search  4.Delete  5.Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
