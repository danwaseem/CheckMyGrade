# CheckMyGrade Application

A comprehensive grade management system built with Python for DATA 200 Lab 1 at San José State University.

## Overview

CheckMyGrade is an object-oriented console-based application for managing student grades, courses, and professor information with secure authentication and data persistence.

### Key Courses

- **DATA 200** - Computational Programming (3 credits)
- **DATA 202** - Mathematics for Data Intelligence (3 credits)
- **DATA 226** - Data Warehousing (4 credits)

---

## Features

✅ **Student Management**
- Add, update, delete student records
- Automatic grade conversion (marks to A+ to F)
- Search students by email, name, or course
- Sort students by email, name, marks, or grade
- Performance timing shown for search and sort

✅ **Course Management**
- Manage 3 courses with descriptions and credits
- Assign professors to courses
- View course statistics (average, median, min, max)

✅ **Professor Management**
- Add, update, delete professor records
- Assign professors to multiple courses
- Generate professor teaching reports

✅ **Secure Authentication**
- SHA256 password hashing
- User registration and login
- Password change functionality
- No plain-text passwords stored

✅ **Reports & Statistics**
- Student grade reports with GPA calculation
- Course performance statistics
- Professor teaching reports

✅ **Data Persistence**
- CSV file storage (students, courses, professors, login)
- Automatic file creation
- Data persists between sessions

---

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- No external dependencies

### Quick Start

1. Create project directory:
```bash
mkdir CheckMyGrade
cd CheckMyGrade
```

2. Files needed:
- `checkmygrade_cli.py` (main application)
- `test_checkmygrade.py` (unit tests)
- `students.csv`, `courses.csv`, `professors.csv`, `login.csv` (auto-generated)

3. Run the application:
```bash
python3 checkmygrade_cli.py
```

4. Run unit tests:
```bash
python3 test_checkmygrade.py
```

---

## Usage Examples

### Register a User
```python
app = CheckMyGradeApp()
app.register_user("student1@sjsu.edu", "password123", "student")
# Password encrypted as SHA256
```

### Add a Student
```python
app.add_student("student1@sjsu.edu", "John", "Doe", "DATA200", 95.0)
# Grade automatically calculated: 95 = A
```

### Search Students
```python
# Search by course
results = app.search_students("DATA200", "course")

# Search by email
results = app.search_students("student1", "email")

# Search by name
results = app.search_students("John", "name")
```

### Sort Students
```python
# Sort by marks (descending)
sorted_students = app.sort_students("marks", ascending=False)

# Sort by grade
sorted_students = app.sort_students("grade", ascending=True)
```

### Generate Reports
```python
# Student report with GPA
app.generate_student_report("student1@sjsu.edu")

# Course report with statistics
app.generate_course_report("DATA200")

# Professor report
app.generate_professor_report("prof1@sjsu.edu")
```

### View Statistics
```python
stats = app.get_course_statistics("DATA200")
print(f"Average: {stats['average']:.2f}")
print(f"Median: {stats['median']:.2f}")
print(f"Highest: {stats['max']:.2f}")
print(f"Lowest: {stats['min']:.2f}")
```

---

## CSV Files

### students.csv
```
email_address,first_name,last_name,course_id,grade,marks
student1@sjsu.edu,John,Doe,DATA200,A,95
student2@sjsu.edu,Jane,Smith,DATA200,A-,92
```

### courses.csv
```
course_id,course_name,description,credits
DATA200,DATA 200 - Computational Programming,Intro to programming,3
DATA202,DATA 202 - Mathematics for Data Intelligence,Math for data,3
DATA226,DATA 226 - Data Warehousing,Data warehouse,4
```

### professors.csv
```
professor_id,name,rank,course_ids
prof1@sjsu.edu,Professor Smith,Senior Professor,DATA200
prof2@sjsu.edu,Professor Doe,Associate Professor,DATA202
```

### login.csv
```
user_id,password,role
student1@sjsu.edu,e3b0c44298fc1c...(SHA256 hash),student
prof1@sjsu.edu,8d969eef6ecad3...(SHA256 hash),professor
```

Note: Passwords stored as SHA256 hashes, not plain text.

---

## Classes

1. **HashFunction** - Password encryption using SHA256
2. **Grades** - Grade scale and mark conversion
3. **Course** - Course information storage
4. **Professor** - Professor details and course assignments
5. **Student** - Student information and grades
6. **LoginUser** - User authentication with password encryption
7. **DataManager** - CSV file operations (read/write)
8. **CheckMyGradeApp** - Main application orchestration

---

## Relationships

### Composition (owns completely)
- CheckMyGradeApp owns DataManager
- LoginUser owns HashFunction

### Aggregation (contains many)
- CheckMyGradeApp contains Students
- CheckMyGradeApp contains Courses
- CheckMyGradeApp contains Professors
- CheckMyGradeApp contains LoginUsers

### Association
- Many Students enrolled in One Course
- Many Professors teach Many Courses

---

## Testing

### Run All Tests
```bash
python3 test_checkmygrade.py
```

### Test Coverage
- Hash function and password verification
- Grade conversion
- CRUD operations (Create, Read, Update, Delete)
- User registration and login
- Search and sort with performance timing
- Statistics calculations (average, median, min, max)
- Data persistence across restarts
- 1000+ records performance testing

### Performance Metrics
- Adding 1000 students: ~0.5-1.0 seconds
- Search operation: ~0.000010 seconds
- Sort operation: ~0.000007 seconds
- Report generation: < 0.1 seconds

---

## Security

🔐 **Password Hashing**
- Passwords hashed using SHA256 (one-way encryption)
- Cannot be decrypted
- Login verifies by comparing hashes
- Stored in login.csv as 64-character hex strings

🔐 **Data Validation**
- Unique IDs for students, courses, professors
- Email validation before storage
- No duplicate course enrollments for same student
- Foreign key relationships maintained

---

## Author

DATA 200 Lab 1 Submission
San José State University
Professor: Paramdeep Saini

---

## License

Academic use only - SJSU DATA 200 Course Assignment
