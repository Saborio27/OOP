import sqlite3


class Student_Master:
    def __init__(self, stu_id, stu_name, stu_major, stu_courses, stu_cgpa):
        self.stu_id = stu_id
        self.stu_name = stu_name
        self.stu_major = stu_major
        self.stu_courses = stu_courses
        self.stu_cgpa = stu_cgpa


class Faculty_Master:
    def __init__(self, fac_id, fac_name, fac_department, fac_teaches_courses):
        self.fac_id = fac_id
        self.fac_name = fac_name
        self.fac_department = fac_department
        self.fac_teaches_courses = fac_teaches_courses


connection = sqlite3.connect('lab5.db')
cursor = connection.cursor()


def create_tables():
    cursor.execute('''CREATE TABLE IF NOT EXISTS Student_Master (
        stu_id INTEGER PRIMARY KEY,
        stu_name TEXT,
        stu_major TEXT,
        stu_courses TEXT,
        stu_cgpa REAL
    )''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS Faculty_Master (
        fac_id INTEGER PRIMARY KEY,
        fac_name TEXT,
        fac_department TEXT,
        fac_teaches_courses TEXT
    )''')
    connection.commit()
    print('Database tables are ready.')


def save_records():
    students = [
        Student_Master(101, 'Andres Saborio', 'Cybersecurity', 'Programming, Networking', 3.8),
        Student_Master(102, 'Maria Lopez', 'Computer Science', 'Python, Calculus', 3.6),
        Student_Master(103, 'James Smith', 'Business', 'Marketing, Economics', 3.5),
        Student_Master(104, 'Sofia Garcia', 'Data Analytics', 'Statistics, Python', 3.9),
        Student_Master(105, 'Daniel Brown', 'Cybersecurity', 'Networking, Security', 3.7)
    ]
    faculty = [
        Faculty_Master(201, 'Dr. Johnson', 'Computer Science', 'Programming, Python'),
        Faculty_Master(202, 'Dr. Wilson', 'Mathematics', 'Calculus, Statistics'),
        Faculty_Master(203, 'Dr. Davis', 'Business', 'Marketing, Economics'),
        Faculty_Master(204, 'Dr. Miller', 'Cybersecurity', 'Networking, Security'),
        Faculty_Master(205, 'Dr. Taylor', 'Data Analytics', 'Data Analysis, Python')
    ]

    for student in students:
        cursor.execute('INSERT OR REPLACE INTO Student_Master VALUES (?, ?, ?, ?, ?)',
                       (student.stu_id, student.stu_name, student.stu_major,
                        student.stu_courses, student.stu_cgpa))
    for professor in faculty:
        cursor.execute('INSERT OR REPLACE INTO Faculty_Master VALUES (?, ?, ?, ?)',
                       (professor.fac_id, professor.fac_name, professor.fac_department,
                        professor.fac_teaches_courses))
    connection.commit()
    print('5 students and 5 faculty members saved successfully.')


def show_students():
    cursor.execute('SELECT * FROM Student_Master ORDER BY stu_id')
    records = cursor.fetchall()
    print('STUDENT RECORDS')
    if not records:
        print('No students found. Please save the records first.')
    for student in records:
        print(f'ID: {student[0]} | Name: {student[1]} | Major: {student[2]} | '
              f'Courses: {student[3]} | CGPA: {student[4]}')


def show_faculty():
    cursor.execute('SELECT * FROM Faculty_Master ORDER BY fac_id')
    records = cursor.fetchall()
    print('FACULTY RECORDS')
    if not records:
        print('No faculty found. Please save the records first.')
    for professor in records:
        print(f'ID: {professor[0]} | Name: {professor[1]} | '
              f'Department: {professor[2]} | Courses: {professor[3]}')


def main():
    create_tables()
    while True:
        print('STUDENT AND FACULTY DATABASE')
        print('1. Save student and faculty records')
        print('2. Display all students')
        print('3. Display all faculty')
        print('4. Display all records')
        print('5. Exit')
        choice = input('Enter your choice (1-5): ').strip()

        if choice == '1':
            save_records()
        elif choice == '2':
            show_students()
        elif choice == '3':
            show_faculty()
        elif choice == '4':
            show_students()
            show_faculty()
        elif choice == '5':
            print('Program closed.')
            break
        else:
            print('Invalid choice. Please enter 1-5.')
    connection.close()


if __name__ == '__main__':
    main()
