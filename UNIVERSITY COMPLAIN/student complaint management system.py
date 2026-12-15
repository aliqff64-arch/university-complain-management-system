
import sqlite3
import hashlib
import secrets


DATABASE = "student_complaints.db"


# Password Security
def hash_password(password, salt=None):

    if salt is None:
        salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        120000
    )

    return salt, password_hash.hex()


# Database Setup
def create_database():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll_number TEXT UNIQUE NOT NULL COLLATE NOCASE,
            department TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            department TEXT NOT NULL,
            subject TEXT NOT NULL,
            description TEXT NOT NULL,
            date TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            FOREIGN KEY (student_id) REFERENCES students(id)
        )
    """)

    connection.commit()
    connection.close()


# Parent Class
class User:

    def __init__(self, name, roll_number, department):
        self.name = name
        self.roll_number = roll_number
        self.department = department


# Child Class
class Student(User):

    def __init__(self, name, roll_number, department, password):
        super().__init__(name, roll_number, department)
        self.password = password

    # Student Registration
    def register_student(self):

        salt, password_hash = hash_password(self.password)

        try:
            connection = sqlite3.connect(DATABASE)
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO students
                (name, roll_number, department, password_hash, salt)
                VALUES (?, ?, ?, ?, ?)
            """, (
                self.name,
                self.roll_number,
                self.department,
                password_hash,
                salt
            ))

            connection.commit()
            connection.close()

            print("\nRegistration Successful!")
            print("--------------------------------")
            print("Student Name :", self.name)
            print("Roll Number  :", self.roll_number)
            print("Department   :", self.department)
            print("--------------------------------")

        except sqlite3.IntegrityError:
            print("\nThis Roll Number is already registered!")

        except sqlite3.Error as error:
            print("\nDatabase Error:", error)


# Registration Form
def student_registration():

    print("\n===================================")
    print("       STUDENT REGISTRATION")
    print("===================================")

    name = input("Enter Student Name: ").strip()
    roll_number = input("Enter Roll Number: ").strip()
    department = input("Enter Department: ").strip()
    password = input("Create Password: ")

    # Input Validation
    if not name or not roll_number or not department or not password:
        print("\nError: All fields are required!")
        return

    if len(password) < 8:
        print("\nPassword must contain at least 8 characters!")
        return

    # Create Student Object
    student = Student(
        name,
        roll_number,
        department,
        password
    )

    student.register_student()


# Main Menu
def main():

    create_database()

    while True:

        print("\n===================================")
        print("  STUDENT COMPLAINT MANAGEMENT")
        print("===================================")
        print("1. Student Registration")
        print("2. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            student_registration()

        elif choice == "2":
            print("\nThank you for using the system!")
            break

        else:
            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()
