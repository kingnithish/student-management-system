"""
main.py
Student Management System - Console Application
Author: Nitish Kumar

A simple, database-backed CLI application to manage student records.
Demonstrates: OOP design, SQL CRUD operations, and a login/auth system.
"""

from database import Database
from models import Student, StudentRepository
from auth import AuthManager


def login_screen(auth: AuthManager):
    print("=" * 50)
    print(" STUDENT MANAGEMENT SYSTEM - LOGIN")
    print("=" * 50)
    print("(Default credentials -> username: admin | password: admin123)")

    for attempt in range(3):
        username = input("Username: ").strip()
        password = input("Password: ").strip()
        user = auth.login(username, password)
        if user:
            print(f"\n✅ Login successful. Welcome, {user['username']}!\n")
            return user
        print(f"❌ Invalid credentials. Attempts left: {2 - attempt}\n")

    print("Too many failed attempts. Exiting.")
    return None


def print_menu():
    print("\n" + "-" * 50)
    print("STUDENT MANAGEMENT SYSTEM - MAIN MENU")
    print("-" * 50)
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. View Statistics")
    print("7. Logout / Exit")
    print("-" * 50)


def print_students(rows):
    if not rows:
        print("No records found.")
        return
    print(f"{'Roll No':<10}{'Name':<20}{'Course':<15}{'Year':<6}{'CGPA':<6}{'Email'}")
    print("-" * 80)
    for r in rows:
        # r = (id, roll_number, name, email, phone, course, year, cgpa, created_at, updated_at)
        print(f"{r[1]:<10}{r[2]:<20}{r[5]:<15}{r[6]:<6}{r[7]:<6}{r[3] or ''}")


def add_student_flow(repo: StudentRepository):
    print("\n-- Add New Student --")
    roll = input("Roll Number: ").strip()
    name = input("Name: ").strip()
    email = input("Email: ").strip()
    phone = input("Phone: ").strip()
    course = input("Course: ").strip()
    try:
        year = int(input("Year (1-4): ").strip())
        cgpa = float(input("CGPA: ").strip() or 0)
    except ValueError:
        print("❌ Year/CGPA must be numeric. Aborting.")
        return

    student = Student(roll, name, email, phone, course, year, cgpa)
    try:
        repo.add_student(student)
        print(f"✅ Student '{name}' added successfully.")
    except Exception as e:
        print(f"❌ Could not add student (roll number may already exist). Error: {e}")


def view_all_flow(repo: StudentRepository):
    print("\n-- All Students --")
    print_students(repo.get_all_students())


def search_flow(repo: StudentRepository):
    keyword = input("\nEnter name / roll number / course to search: ").strip()
    print_students(repo.search_students(keyword))


def update_flow(repo: StudentRepository):
    roll = input("\nEnter Roll Number of student to update: ").strip()
    existing = repo.get_student_by_roll(roll)
    if not existing:
        print("❌ No student found with that roll number.")
        return

    print("Leave a field blank to keep it unchanged.")
    fields = {}
    name = input(f"Name [{existing[2]}]: ").strip()
    if name: fields["name"] = name
    email = input(f"Email [{existing[3]}]: ").strip()
    if email: fields["email"] = email
    phone = input(f"Phone [{existing[4]}]: ").strip()
    if phone: fields["phone"] = phone
    course = input(f"Course [{existing[5]}]: ").strip()
    if course: fields["course"] = course
    year = input(f"Year [{existing[6]}]: ").strip()
    if year: fields["year"] = int(year)
    cgpa = input(f"CGPA [{existing[7]}]: ").strip()
    if cgpa: fields["cgpa"] = float(cgpa)

    if repo.update_student(roll, **fields):
        print("✅ Student record updated.")
    else:
        print("❌ Update failed.")


def delete_flow(repo: StudentRepository):
    roll = input("\nEnter Roll Number of student to delete: ").strip()
    confirm = input(f"Are you sure you want to delete '{roll}'? (y/n): ").strip().lower()
    if confirm == "y":
        if repo.delete_student(roll):
            print("✅ Student deleted.")
        else:
            print("❌ No student found with that roll number.")


def stats_flow(repo: StudentRepository):
    print("\n-- Statistics --")
    print(f"Total Students : {repo.count_students()}")
    print(f"Average CGPA   : {repo.average_cgpa()}")


def main():
    db = Database()
    auth = AuthManager(db)
    repo = StudentRepository(db)

    user = login_screen(auth)
    if not user:
        db.close()
        return

    while True:
        print_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_student_flow(repo)
        elif choice == "2":
            view_all_flow(repo)
        elif choice == "3":
            search_flow(repo)
        elif choice == "4":
            update_flow(repo)
        elif choice == "5":
            delete_flow(repo)
        elif choice == "6":
            stats_flow(repo)
        elif choice == "7":
            print("\nGoodbye! 👋")
            break
        else:
            print("❌ Invalid choice. Please enter a number between 1-7.")

    db.close()


if __name__ == "__main__":
    main()
