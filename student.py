from database import get_connection

def add_student(name, age, course, email):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO students (name, age, course, email) VALUES (?, ?, ?, ?)",
            (name, age, course, email)
        )
        conn.commit()
        print("✅ Student added successfully!")
    except Exception as e:
        print("❌ Error:", e)
    finally:
        conn.close()

def view_students():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    if records:
        for row in records:
            print(row)
    else:
        print("⚠ No student records found.")
    conn.close()

def update_student(student_id, course):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE students SET course=? WHERE id=?",
        (course, student_id)
    )
    conn.commit()
    print("🔄 Student updated successfully!")
    conn.close()

def delete_student(student_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    print("🗑 Student deleted successfully!")
    conn.close()
