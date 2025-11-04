# CheckMyGrade Application

A comprehensive grade management system built with Python for DATA 200 Lab 1 at San José State University. This application manages student information, course details, professor assignments, and grade tracking with secure authentication and professional reporting capabilities.

## Overview

CheckMyGrade is an object-oriented console-based application that demonstrates proper OOP design principles including composition, aggregation, and data persistence.

### Key Courses Included

- **DATA 200** - Computational Programming (3 credits)
- **DATA 202** - Mathematics for Data Intelligence (3 credits)
- **DATA 226** - Data Warehousing (4 credits)

---

## System Architecture

### 1. Class Diagram

classDiagram
class CheckMyGradeApp {
-DataManager data_manager
-List~Student~ students
-List~Course~ courses
-List~Professor~ professors
-List~LoginUser~ login_users
-LoginUser current_user
+load_all_data()
+save_all_data()
+register_user(user_id, password, role) bool
+login(user_id, password) bool
+change_password(user_id, old_password, new_password) bool
+add_student(email, first_name, last_name, course_id, marks) bool
+delete_student(email, course_id) bool
+update_student(email, course_id, marks, first_name, last_name) bool
+search_students(query, search_field) List~Student~
+sort_students(sort_by, ascending) List~Student~
+display_students(students)
+add_course(course_id, course_name, description, credits) bool
+delete_course(course_id) bool
+add_professor(professor_id, name, rank, course_ids) bool
+generate_student_report(email)
+generate_course_report(course_id)
+get_course_statistics(course_id) Dict
}

class DataManager {
    -String data_dir
    -String students_file
    -String courses_file
    -String professors_file
    -String login_file
    +load_students() List~Student~
    +save_students(students)
    +load_courses() List~Course~
    +save_courses(courses)
    +load_professors() List~Professor~
    +save_professors(professors)
    +load_login_users() List~LoginUser~
    +save_login_users(users)
}

class Student {
    -String email_address
    -String first_name
    -String last_name
    -String course_id
    -String grade
    -float marks
    +to_dict() Dict
    +from_dict(data) Student
}

class Course {
    -String course_id
    -String course_name
    -String description
    -int credits
    +to_dict() Dict
    +from_dict(data) Course
}

class Professor {
    -String professor_id
    -String name
    -String rank
    -List~String~ course_ids
    +to_dict() Dict
    +from_dict(data) Professor
}

class LoginUser {
    -String user_id
    -String password
    -String role
    -HashFunction hash_function
    +encrypt_password(plain_password) String
    +verify_password(plain_password) bool
    +to_dict() Dict
    +from_dict(data) LoginUser
}

class HashFunction {
    +get_hash_value(message, hash_type) String
    +verify_password(plain_password, hashed_password) bool
}

class Grades {
    -Dict GRADE_SCALE
    +get_letter_grade(marks) String$
    +display_grade_report()$
}

CheckMyGradeApp "1" *-- "1" DataManager : composition
CheckMyGradeApp "1" o-- "*" Student : aggregation
CheckMyGradeApp "1" o-- "*" Course : aggregation
CheckMyGradeApp "1" o-- "*" Professor : aggregation
CheckMyGradeApp "1" o-- "*" LoginUser : aggregation

Student "*" -- "1" Course : enrolled_in
Professor "*" -- "*" Course : teaches

LoginUser "1" *-- "1" HashFunction : composition

Student --> Grades : uses
CheckMyGradeApp --> Grades : uses

style CheckMyGradeApp fill:#ff9999
style DataManager fill:#99ccff
style Student fill:#99ff99
style Course fill:#ffcc99
style Professor fill:#ff99ff
style LoginUser fill:#ffff99
style HashFunction fill:#99ffff
style Grades fill:#ccccff

### 2. System Architecture (Component Diagram)

graph TB
subgraph "CheckMyGrade Application"
subgraph "Presentation Layer"
Console["Console Interface"]
end

    subgraph "Business Logic Layer"
        App["CheckMyGradeApp"]
        SM["Student Manager"]
        CM["Course Manager"]
        PM["Professor Manager"]
        Auth["Authentication"]
        Stats["Statistics Engine"]
        Reports["Report Generator"]
    end
    
    subgraph "Data Layer"
        DM["DataManager"]
        CSV["CSV Storage"]
    end
    
    subgraph "Security Layer"
        Hash["HashFunction"]
        Encrypt["SHA256 Encryption"]
    end
end

Console -->|user commands| App
App -->|manage| SM
App -->|manage| CM
App -->|manage| PM
App -->|authenticate| Auth
App -->|calculate| Stats
App -->|generate| Reports

SM -->|persist| DM
CM -->|persist| DM
PM -->|persist| DM
Auth -->|persist| DM

DM -->|read/write| CSV

Auth -->|hash| Hash
Hash -->|encrypt| Encrypt

### 3. User Authentication Flow (State Diagram)

stateDiagram-v2
[*] --> NotAuthenticated

NotAuthenticated --> RegisterUser: register_user()
RegisterUser --> CheckingRegistration: validate credentials
CheckingRegistration --> UserCreated: credentials valid
UserCreated --> NotAuthenticated: registration complete

NotAuthenticated --> LoginAttempt: login()
LoginAttempt --> VerifyPassword: check password hash
VerifyPassword --> Authenticated: password correct
VerifyPassword --> LoginFailed: password incorrect
LoginFailed --> NotAuthenticated: failed

Authenticated --> ChangePassword: change_password()
ChangePassword --> Authenticated: password updated

Authenticated --> Logout: logout/session end
Logout --> [*]


### 4. Data Sequence (User Registration & Course Addition)

sequenceDiagram
participant User
participant App as CheckMyGradeApp
participant Hash as HashFunction
participant DM as DataManager
participant CSV as CSV Files

User->>App: register_user(email, password, role)
App->>Hash: encrypt_password(password)
Hash->>Hash: SHA256(password)
Hash-->>App: hashed_password
App->>DM: save_login_users(users)
DM->>CSV: write to login.csv
CSV-->>DM: file saved
DM-->>App: success
App-->>User: User registered!

User->>App: add_course(course_id, name, desc)
App->>DM: save_courses(courses)
DM->>CSV: write to courses.csv
CSV-->>DM: file saved
App-->>User: Course added!

User->>App: add_student(email, name, course_id, marks)
App->>App: calculate_grade(marks)
App->>DM: save_students(students)
DM->>CSV: write to students.csv
CSV-->>DM: file saved
App-->>User: Student added!

### 5. Entity Relationship Diagram (Database)

erDiagram
STUDENT ||--o{ COURSE : enrolls_in
PROFESSOR ||--o{ COURSE : teaches

STUDENT {
    string email_address PK
    string first_name
    string last_name
    string course_id FK
    string grade
    float marks
}

COURSE {
    string course_id PK
    string course_name
    string description
    int credits
}

PROFESSOR {
    string professor_id PK
    string name
    string rank
    string "course_ids(CSV)"
}

LOGIN_USER {
    string user_id PK
    string password "SHA256 Hash"
    string role
}

---

## Features

✅ **Student Management**
- Add, update, delete student records
- Track grades and marks
- Automatic letter grade conversion (A+ to F)
- Search students by email, name, or course
- Sort students by email, name, marks, or grade
- Performance timing for search and sort operations

✅ **Course Management**
- Three predefined courses (DATA 200, 202, 226)
- Course descriptions and credit tracking
- Professor assignments
- Course statistics (average, median, min, max)

✅ **Professor Management**
- Add, update, delete professor records
- Assign professors to multiple courses
- View teaching assignments
- Generate professor teaching reports

✅ **Secure Authentication**
- SHA256 password hashing (industry-standard)
- User registration with password encryption
- User login with hash verification
- Password change functionality
- No plain-text passwords stored

✅ **Reports & Statistics**
- Student grade reports with GPA calculation
- Course statistics with performance metrics
- Professor teaching reports
- Professional formatted output

✅ **Data Persistence**
- CSV file storage for all entities
- Automatic file creation and initialization
- Data loads and persists across sessions
- Proper data validation and foreign key relationships

---

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- No external dependencies required

### Quick Start

**1. Create project directory**
mkdir CheckMyGrade
cd CheckMyGrade


**2. Save the files**
- `checkmygrade_v2.py`
- `test_checkmygrade.py`
- `README.md` (this file)

**3. Run the application**
python checkmygrade_updated.py

or
python3 checkmygrade_updated.py


You will see:
- Sample courses, professors, and students added
- Demonstration of all features
- CSV files created automatically
- Performance timing measurements

**4. Run unit tests**
python test_checkmygrade.py

or
python3 test_checkmygrade.py


You will see:
- 25+ unit tests executing
- Test coverage for all functionality
- 1000+ records performance test
- All tests passing

---

## Usage Examples

### Register a User
app = CheckMyGradeApp()
app.register_user("danish@sjsu.edu", "password123", "student")

Password stored as SHA256 hash, not plain text!

### Add a Student
app.add_student("danish@sjsu.edu", "Danish", "Waseem", "DATA200", 95.0)

Grade automatically converted to 'A'

### Search Students
Search by course
results = app.search_students("DATA200", "course")

Search by email
results = app.search_students("student", "email")

Search by name
results = app.search_students("Danish", "name")


### Sort Students
Sort by marks (descending)
sorted_students = app.sort_students("marks", ascending=False)

Sort by grade
sorted_students = app.sort_students("grade", ascending=True)

Sort by email
sorted_students = app.sort_students("email", ascending=True)


### Generate Reports
Student report with GPA
app.generate_student_report("danish@sjsu.edu")

Course report with statistics
app.generate_course_report("DATA200")

Professor teaching report
app.generate_professor_report("paramdeep@sjsu.edu")


### Get Course Statistics
stats = app.get_course_statistics("DATA200")
print(f"Average: {stats['average']:.2f}")
print(f"Median: {stats['median']:.2f}")
print(f"Total Students: {stats['total_students']}")


---

## Database Schema (CSV Files)

### students.csv
email_address,first_name,last_name,course_id,grade,marks
student1@sjsu.edu,Danish,Waseem,DATA200,A,95.5
student1@sjsu.edu,Danish,Waseem,DATA202,B+,88.0
student2@sjsu.edu,Kavan,Kumar,DATA200,A-,92.0


### courses.csv
course_id,course_name,description,credits
DATA200,DATA 200 - Computational Programming,Introduction to computational programming,3
DATA202,DATA 202 - Mathematics for Data Intelligence,Mathematical foundations for data science,3
DATA226,DATA 226 - Data Warehousing,Data warehouse design and implementation,4


### professors.csv
professor_id,name,rank,course_ids
paramdeep@sjsu.edu,Profeesor Paramdeep Saini,Senior Professor,DATA200
eduardo@sjsu.edu,Profeesor Eduardo Chan, AssociateProfessor,DATA202
keeyong@sjsu.edu,Keeyong Han,Professor,DATA226

### login.csv
user_id,password,role
danish@sjsu.edu,ef92b778bafe771e89245b89ecbc08a3a5c07e...,student
paramdeep@sjsu.edu,4e8e71bd931473bb5ac11a7e0d6ecc1f2f31ad...,professor

*(Passwords are stored as SHA256 hashes - NOT plain text)*

---

## Testing

### Run All Tests
python test_checkmygrade.py


### Test Coverage Includes
- ✅ Hash function and password verification
- ✅ Grade conversion (marks to letter grades)
- ✅ Course add, delete, update, duplicate handling
- ✅ Professor add, delete, update operations
- ✅ Student add, delete, update operations
- ✅ User registration with password encryption
- ✅ Login success and failure scenarios
- ✅ Password change functionality
- ✅ Search with performance timing (1000+ records)
- ✅ Sort with performance timing (1000+ records)
- ✅ Course statistics calculations
- ✅ Data persistence across restarts

---

## Performance Metrics

With 1000+ student records:
- **Adding 1000 students**: ~0.5-1.0 seconds
- **Search operation**: ~0.0001-0.001 seconds
- **Sort operation**: ~0.001-0.005 seconds
- **Report generation**: < 0.1 seconds
- **CSV read/write**: < 0.1 seconds

---

## Class Relationships

### Composition (*--)
- **CheckMyGradeApp *-- DataManager** → App owns/controls the DataManager
- **LoginUser *-- HashFunction** → User owns the hash function

### Aggregation (o--)
- **CheckMyGradeApp o-- Students** → App contains many students
- **CheckMyGradeApp o-- Courses** → App contains many courses
- **CheckMyGradeApp o-- Professors** → App contains many professors
- **CheckMyGradeApp o-- LoginUsers** → App contains many users

### Association (--)
- **Student -- Course** → Student is enrolled in Course (many-to-one)
- **Professor -- Course** → Professor teaches Course (many-to-many)

### Dependency (-->)
- **Student --> Grades** → Student uses Grades for conversion
- **CheckMyGradeApp --> Grades** → App uses Grades for conversion

---

## Security

🔐 **Password Security**
- Passwords are **hashed** using SHA256 (one-way transformation)
- **Cannot be decrypted** - industry-standard practice
- Login verifies by comparing hash values
- Passwords stored in login.csv as 64-character hex strings

🔐 **Data Validation**
- Student/Course/Professor IDs are unique
- Email addresses validated before storage
- Null checks on required fields
- Foreign key relationships maintained
- No duplicate course enrollments for same student

---

## Author

Student submission for DATA 200 - Lab 1  
San José State University  
Professor: Paramdeep Saini

---

## License

Academic use only - SJSU DATA 200 Course Assignment
