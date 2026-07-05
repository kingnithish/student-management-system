"""
models.py
Defines the Student class and StudentRepository (CRUD operations).
Demonstrates OOP principles: encapsulation and separation of concerns.
"""


class Student:
    """Represents a single student record (a plain data object)."""

    def __init__(self, roll_number, name, email, phone, course, year, cgpa=0.0, id=None):
        self.id = id
        self.roll_number = roll_number
        self.name = name
        self.email = email
        self.phone = phone
        self.course = course
        self.year = year
        self.cgpa = cgpa

    def __str__(self):
        return (f"[{self.roll_number}] {self.name} | {self.course} | "
                f"Year {self.year} | CGPA: {self.cgpa}")


class StudentRepository:
    """
    Handles all CRUD (Create, Read, Update, Delete) operations
    for student records. Keeps SQL logic separate from business logic.
    """

    def __init__(self, db):
        self.db = db

    # ---------- CREATE ----------
    def add_student(self, student: Student):
        cursor = self.db.get_cursor()
        now = self.db.timestamp()
        cursor.execute("""
            INSERT INTO students
            (roll_number, name, email, phone, course, year, cgpa, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (student.roll_number, student.name, student.email, student.phone,
              student.course, student.year, student.cgpa, now, now))
        self.db.commit()
        return cursor.lastrowid

    # ---------- READ ----------
    def get_all_students(self):
        cursor = self.db.get_cursor()
        cursor.execute("SELECT * FROM students ORDER BY id")
        return cursor.fetchall()

    def get_student_by_roll(self, roll_number):
        cursor = self.db.get_cursor()
        cursor.execute("SELECT * FROM students WHERE roll_number = ?", (roll_number,))
        return cursor.fetchone()

    def search_students(self, keyword):
        cursor = self.db.get_cursor()
        like_term = f"%{keyword}%"
        cursor.execute("""
            SELECT * FROM students
            WHERE name LIKE ? OR roll_number LIKE ? OR course LIKE ?
        """, (like_term, like_term, like_term))
        return cursor.fetchall()

    # ---------- UPDATE ----------
    def update_student(self, roll_number, **fields):
        if not fields:
            return False
        cursor = self.db.get_cursor()
        set_clause = ", ".join(f"{key} = ?" for key in fields)
        values = list(fields.values())
        values.append(self.db.timestamp())
        values.append(roll_number)
        cursor.execute(f"""
            UPDATE students SET {set_clause}, updated_at = ?
            WHERE roll_number = ?
        """, values)
        self.db.commit()
        return cursor.rowcount > 0

    # ---------- DELETE ----------
    def delete_student(self, roll_number):
        cursor = self.db.get_cursor()
        cursor.execute("DELETE FROM students WHERE roll_number = ?", (roll_number,))
        self.db.commit()
        return cursor.rowcount > 0

    # ---------- STATS ----------
    def count_students(self):
        cursor = self.db.get_cursor()
        cursor.execute("SELECT COUNT(*) FROM students")
        return cursor.fetchone()[0]

    def average_cgpa(self):
        cursor = self.db.get_cursor()
        cursor.execute("SELECT AVG(cgpa) FROM students")
        result = cursor.fetchone()[0]
        return round(result, 2) if result else 0.0
