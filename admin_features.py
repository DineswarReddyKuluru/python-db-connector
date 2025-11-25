from db_connection import a
curObj = a.cursor()

def add_student():
    print("Adding a new student...")
    n=int(input("Enter number of students to add: "))
    for _ in range(n):
        id = input("Enter student ID: ")
        name = input("Enter student name: ")
        age = input("Enter student age: ")
        branch = input("Enter student branch: ")
        curObj.execute("INSERT INTO students (STUD_ID, STUD_NAME, AGE, BRANCH) VALUES (%s, %s, %s, %s)", (id, name, age, branch))
        a.commit()
        print(f"Student {_} added successfully.")

def get_student():

    print("Choose an option:")
    print("1. Fetch all student records")
    print("2. Fetch one student record by ID")
    
    choice = input("Enter your choice (1 or 2): ")

    # --- Condition 1: Fetch ALL rows ---
    if choice == "1":
        curObj.execute("SELECT * FROM students")
        rows = curObj.fetchall()

        if rows:
            print("\nAll Student Records:")
            for stu in rows:
                print(f"ID={stu[0]}, Name={stu[1]}, Age={stu[2]}, Branch={stu[3]}")
        else:
            print("No student records found.")

    # --- Condition 2: Fetch ONE row ---
    elif choice == "2":
        stud_id = input("Enter student ID to fetch: ")
        curObj.execute("SELECT * FROM students WHERE STUD_ID = %s", (stud_id,))
        student = curObj.fetchone()

        if student:
            print(f"\nStudent Details: ID={student[0]}, Name={student[1]}, Age={student[2]}, Branch={student[3]}")
        else:
            print("Student not found.")

    # --- Invalid choice ---
    else:
        print("Invalid choice. Please enter 1 or 2.")


def update_student():
    print("Updating student details...")
    id = input("Enter student ID to update: ")
    name = input("Enter new student name: ")
    age = input("Enter new student age: ")
    branch = input("Enter new student branch: ")
    curObj.execute("UPDATE students SET STUD_NAME = %s, AGE = %s, BRANCH = %s WHERE STUD_ID = %s", (name, age, branch, id))
    a.commit()
    print("Student updated successfully.")

def delete_student():
    print("Deleting a student...")
    id = input("Enter student ID to delete: ")
    curObj.execute("DELETE FROM students WHERE STUD_ID = %s", (id,))
    a.commit()
    print("Student deleted successfully.")
def task_upload():
    print("Adding a new task...")
    topic = input("Enter task topic: ")
    doc = input("Enter task doc link: ")
    date = input("Enter task date (YYYY-MM-DD): ")
    curObj.execute("INSERT INTO task (task_topic, task_doc, task_date) VALUES (%s, %s, %s)", (topic, doc, date))
    a.commit()
    print("Task added successfully.")

def recorded_video_upload():
    print("Uploading a recorded video...")
    topic = input("Enter record topic: ")
    link = input("Enter recorded link: ")
    curObj.execute("INSERT INTO recorded_videos (record_topic, recorded_link) VALUES (%s, %s)", (topic, link))
    a.commit()
    print("Recorded video uploaded successfully.")


