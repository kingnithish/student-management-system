# 🎓 Student Management System

A console-based Student Management System built with **Python** and **SQL (SQLite)**, featuring a secure login system and full CRUD functionality.

## 📌 Features

- 🔐 **Login System** — Secure authentication with SHA-256 password hashing
- ➕ **Add Student** — Insert new student records with validation
- 📋 **View All Students** — Display all records in a clean tabular format
- 🔍 **Search Student** — Search by name, roll number, or course
- ✏️ **Update Student** — Edit existing records field-by-field
- 🗑️ **Delete Student** — Remove records with confirmation prompt
- 📊 **Statistics** — View total student count and average CGPA

## 🛠️ Tech Stack

- **Language:** Python 3
- **Database:** SQLite (SQL)
- **Concepts used:** Object-Oriented Programming (OOP), CRUD operations, database schema design, password hashing

## 📂 Project Structure

```
student-management-system/
├── main.py          # CLI application entry point
├── database.py       # Database connection & schema (SQL)
├── models.py         # Student class + CRUD repository (OOP)
├── auth.py            # Login/authentication logic
└── README.md
```

## 🚀 How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/student-management-system.git
   cd student-management-system
   ```

2. Run the application (no extra installation needed — uses Python's built-in `sqlite3`):
   ```bash
   python main.py
   ```

3. Log in with the default credentials:
   ```
   Username: admin
   Password: admin123
   ```

## 🗄️ Database Schema

**students table**

| Column      | Type    | Description              |
|-------------|---------|---------------------------|
| id          | INTEGER | Primary key               |
| roll_number | TEXT    | Unique student roll number|
| name        | TEXT    | Student name               |
| email       | TEXT    | Contact email               |
| phone       | TEXT    | Contact phone               |
| course      | TEXT    | Enrolled course              |
| year        | INTEGER | Current year of study        |
| cgpa        | REAL    | Current CGPA                  |

**users table** — stores login credentials with hashed passwords.

## 🎯 What I Learned

- Structuring a project using OOP principles (separating models, database, and auth logic)
- Writing raw SQL queries for CRUD operations
- Implementing a basic authentication system with password hashing
- Building a clean, user-friendly command-line interface

## 👤 Author

**Nitish Kumar**
- LinkedIn: [linkedin.com/in/nitish-kumar-57a168284](https://www.linkedin.com/in/nitish-kumar-57a168284)
- GitHub: [your-github-username]

## 📄 License

This project is open source and available for learning purposes.
