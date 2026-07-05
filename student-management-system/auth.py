"""
auth.py
Simple login/authentication system for the Student Management System.
Passwords are hashed with SHA-256 before storage (never stored in plain text).
"""

import hashlib


class AuthManager:
    """Handles user registration and login verification."""

    def __init__(self, db):
        self.db = db
        self._ensure_default_admin()

    @staticmethod
    def _hash_password(password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()

    def _ensure_default_admin(self):
        """Creates a default admin account (admin/admin123) on first run."""
        cursor = self.db.get_cursor()
        cursor.execute("SELECT COUNT(*) FROM users")
        if cursor.fetchone()[0] == 0:
            self.register("admin", "admin123", role="admin")

    def register(self, username, password, role="admin"):
        cursor = self.db.get_cursor()
        try:
            cursor.execute("""
                INSERT INTO users (username, password, role, created_at)
                VALUES (?, ?, ?, ?)
            """, (username, self._hash_password(password), role, self.db.timestamp()))
            self.db.commit()
            return True
        except Exception:
            return False  # username already exists

    def login(self, username, password):
        cursor = self.db.get_cursor()
        cursor.execute("SELECT password, role FROM users WHERE username = ?", (username,))
        row = cursor.fetchone()
        if row and row[0] == self._hash_password(password):
            return {"username": username, "role": row[1]}
        return None
