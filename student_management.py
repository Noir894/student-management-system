"""
Student Management System
Python + MySQL

Features:
1. Add Student
2. View All Students
3. Search Student (by roll no or name)
4. Update Student
5. Delete Student
6. View Students by Course
7. Exit
"""

import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG


def get_connection():
    """MySQL se connection banata hai"""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        print(f"\n❌ Database connection error: {e}")
        return None


def add_student():
    print("\n--- Add New Student ---")
    roll_no = input("Roll No: ").strip()
    name = input("Name: ").strip()
    course = input("Course: ").strip()
    semester = input("Semester: ").strip()
    email = input("Email: ").strip()
    phone = input("Phone: ").strip()
    address = input("Address: ").strip()
    dob = input("Date of Birth (YYYY-MM-DD): ").strip()

    if not roll_no or not name or not course:
        print("❌ Roll No, Name aur Course zaroori hain!")
        return

    connection = get_connection()
    if not connection:
        return

    try:
        cursor = connection.cursor()
        query = """
            INSERT INTO students (roll_no, name, course, semester, email, phone, address, dob)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        values = (roll_no, name, course, semester or None, email, phone, address, dob or None)
        cursor.execute(query, values)
        connection.commit()
        print(f"✅ Student '{name}' successfully add ho gaya!")
    except Error as e:
        print(f"❌ Error: {e}")
    finally:
        cursor.close()
        connection.close()


def view_all_students():
    print("\n--- All Students ---")
    connection = get_connection()
    if not connection:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT id, roll_no, name, course, semester, email, phone FROM students ORDER BY id")
        rows = cursor.fetchall()

        if not rows:
            print("Koi student record nahi mila.")
            return

        print(f"\n{'ID':<5}{'Roll No':<12}{'Name':<20}{'Course':<15}{'Sem':<5}{'Email':<25}{'Phone':<12}")
        print("-" * 95)
        for row in rows:
            print(f"{row[0]:<5}{row[1]:<12}{row[2]:<20}{row[3]:<15}{str(row[4]):<5}{str(row[5] or ''):<25}{str(row[6] or ''):<12}")
    except Error as e:
        print(f"❌ Error: {e}")
    finally:
        cursor.close()
        connection.close()


def search_student():
    print("\n--- Search Student ---")
    keyword = input("Roll No ya Name enter karo: ").strip()

    connection = get_connection()
    if not connection:
        return

    try:
        cursor = connection.cursor()
        query = "SELECT * FROM students WHERE roll_no = %s OR name LIKE %s"
        cursor.execute(query, (keyword, f"%{keyword}%"))
        rows = cursor.fetchall()

        if not rows:
            print("❌ Koi matching student nahi mila.")
            return

        for row in rows:
            print("\n--------------------------")
            print(f"ID       : {row[0]}")
            print(f"Roll No  : {row[1]}")
            print(f"Name     : {row[2]}")
            print(f"Course   : {row[3]}")
            print(f"Semester : {row[4]}")
            print(f"Email    : {row[5]}")
            print(f"Phone    : {row[6]}")
            print(f"Address  : {row[7]}")
            print(f"DOB      : {row[8]}")
    except Error as e:
        print(f"❌ Error: {e}")
    finally:
        cursor.close()
        connection.close()


def update_student():
    print("\n--- Update Student ---")
    roll_no = input("Jis student ko update karna hai uska Roll No: ").strip()

    connection = get_connection()
    if not connection:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM students WHERE roll_no = %s", (roll_no,))
        student = cursor.fetchone()

        if not student:
            print("❌ Ye Roll No exist nahi karta.")
            return

        print("Naya value daalo (khaali chhodne par purana value rahega):")
        name = input(f"Name [{student[2]}]: ").strip() or student[2]
        course = input(f"Course [{student[3]}]: ").strip() or student[3]
        semester = input(f"Semester [{student[4]}]: ").strip() or student[4]
        email = input(f"Email [{student[5]}]: ").strip() or student[5]
        phone = input(f"Phone [{student[6]}]: ").strip() or student[6]
        address = input(f"Address [{student[7]}]: ").strip() or student[7]

        update_query = """
            UPDATE students
            SET name=%s, course=%s, semester=%s, email=%s, phone=%s, address=%s
            WHERE roll_no=%s
        """
        cursor.execute(update_query, (name, course, semester, email, phone, address, roll_no))
        connection.commit()
        print("✅ Student details update ho gaye!")
    except Error as e:
        print(f"❌ Error: {e}")
    finally:
        cursor.close()
        connection.close()


def delete_student():
    print("\n--- Delete Student ---")
    roll_no = input("Jis student ko delete karna hai uska Roll No: ").strip()

    connection = get_connection()
    if not connection:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT name FROM students WHERE roll_no = %s", (roll_no,))
        result = cursor.fetchone()

        if not result:
            print("❌ Ye Roll No exist nahi karta.")
            return

        confirm = input(f"Kya aap sach mein '{result[0]}' ka record delete karna chahte ho? (yes/no): ").strip().lower()
        if confirm != "yes":
            print("Delete cancel kar diya gaya.")
            return

        cursor.execute("DELETE FROM students WHERE roll_no = %s", (roll_no,))
        connection.commit()
        print("✅ Student record delete ho gaya!")
    except Error as e:
        print(f"❌ Error: {e}")
    finally:
        cursor.close()
        connection.close()


def view_by_course():
    print("\n--- View Students by Course ---")
    course = input("Course name enter karo: ").strip()

    connection = get_connection()
    if not connection:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT id, roll_no, name, semester FROM students WHERE course LIKE %s", (f"%{course}%",))
        rows = cursor.fetchall()

        if not rows:
            print("❌ Is course mein koi student nahi mila.")
            return

        print(f"\n{'ID':<5}{'Roll No':<12}{'Name':<20}{'Semester':<10}")
        print("-" * 50)
        for row in rows:
            print(f"{row[0]:<5}{row[1]:<12}{row[2]:<20}{str(row[3]):<10}")
    except Error as e:
        print(f"❌ Error: {e}")
    finally:
        cursor.close()
        connection.close()


def main_menu():
    while True:
        print("\n" + "=" * 40)
        print("   STUDENT MANAGEMENT SYSTEM")
        print("=" * 40)
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. View Students by Course")
        print("7. Exit")
        print("=" * 40)

        choice = input("Apna option chuno (1-7): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_all_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            view_by_course()
        elif choice == "7":
            print("\nProgram band ho raha hai. Dhanyavaad! 👋")
            break
        else:
            print("❌ Galat option! 1 se 7 ke beech chuno.")


if __name__ == "__main__":
    main_menu()
