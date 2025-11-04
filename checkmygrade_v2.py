# CheckMyGrade Application - Complete with Interactive CLI Menu
# Author: Data 200 Lab 1
# This is the COMPLETE file with all classes and interactive menu

import csv
import hashlib
import os
import time
from typing import List, Dict, Optional

# ==================== Hash Functions ====================
class HashFunction:
    """Handle password hashing using SHA256"""
    
    def get_hash_value(self, message: str, hash_type: str = 'SHA256') -> str:
        """Generate hash value for given message"""
        if hash_type.upper() == 'SHA256':
            hash_obj = hashlib.sha256()
            hash_obj.update(message.encode('utf-8'))
            return hash_obj.hexdigest()
        elif hash_type.upper() == 'MD5':
            hash_obj = hashlib.md5()
            hash_obj.update(message.encode('utf-8'))
            return hash_obj.hexdigest()
        else:
            raise ValueError("Unsupported hash type. Use SHA256 or MD5")
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Verify if plain password matches hashed password"""
        return self.get_hash_value(plain_password) == hashed_password


# ==================== Grades Class ====================
class Grades:
    """Manages grade definitions and conversions"""
    
    GRADE_SCALE = {
        'A+': (97, 100),
        'A': (93, 96),
        'A-': (90, 92),
        'B+': (87, 89),
        'B': (83, 86),
        'B-': (80, 82),
        'C+': (77, 79),
        'C': (73, 76),
        'C-': (70, 72),
        'D+': (67, 69),
        'D': (63, 66),
        'D-': (60, 62),
        'F': (0, 59)
    }
    
    @staticmethod
    def get_letter_grade(marks: float) -> str:
        """Convert numeric marks to letter grade"""
        for grade, (min_mark, max_mark) in Grades.GRADE_SCALE.items():
            if min_mark <= marks <= max_mark:
                return grade
        return 'F'
    
    @staticmethod
    def display_grade_report():
        """Display the grading scale"""
        print("\n=== Grade Scale ===")
        for grade, (min_mark, max_mark) in Grades.GRADE_SCALE.items():
            print(f"{grade}: {min_mark}-{max_mark}")


# ==================== Course Class ====================
class Course:
    """Manages course information"""
    
    def __init__(self, course_id: str, course_name: str, description: str = "", credits: int = 3):
        self.course_id = course_id
        self.course_name = course_name
        self.description = description
        self.credits = credits
    
    def to_dict(self) -> Dict:
        """Convert course object to dictionary"""
        return {
            'course_id': self.course_id,
            'course_name': self.course_name,
            'description': self.description,
            'credits': self.credits
        }
    
    @staticmethod
    def from_dict(data: Dict) -> 'Course':
        """Create course object from dictionary"""
        return Course(
            data['course_id'],
            data['course_name'],
            data.get('description', ''),
            int(data.get('credits', 3))
        )


# ==================== Professor Class ====================
class Professor:
    """Manages professor information"""
    
    def __init__(self, professor_id: str, name: str, rank: str, course_ids: List[str] = None):
        self.professor_id = professor_id
        self.name = name
        self.rank = rank
        self.course_ids = course_ids if course_ids else []
    
    def to_dict(self) -> Dict:
        """Convert professor object to dictionary"""
        return {
            'professor_id': self.professor_id,
            'name': self.name,
            'rank': self.rank,
            'course_ids': ','.join(self.course_ids)
        }
    
    @staticmethod
    def from_dict(data: Dict) -> 'Professor':
        """Create professor object from dictionary"""
        course_ids = data.get('course_ids', '').split(',') if data.get('course_ids') else []
        return Professor(
            data['professor_id'],
            data['name'],
            data['rank'],
            course_ids
        )


# ==================== Student Class ====================
class Student:
    """Manages student information and grades"""
    
    def __init__(self, email_address: str, first_name: str, last_name: str, 
                 course_id: str = "", grade: str = "", marks: float = 0.0):
        self.email_address = email_address
        self.first_name = first_name
        self.last_name = last_name
        self.course_id = course_id
        self.grade = grade
        self.marks = marks
    
    def to_dict(self) -> Dict:
        """Convert student object to dictionary"""
        return {
            'email_address': self.email_address,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'course_id': self.course_id,
            'grade': self.grade,
            'marks': str(self.marks)
        }
    
    @staticmethod
    def from_dict(data: Dict) -> 'Student':
        """Create student object from dictionary"""
        return Student(
            data['email_address'],
            data['first_name'],
            data['last_name'],
            data.get('course_id', ''),
            data.get('grade', ''),
            float(data.get('marks', 0))
        )


# ==================== LoginUser Class ====================
class LoginUser:
    """Manages user authentication"""
    
    def __init__(self, user_id: str, password: str, role: str):
        self.user_id = user_id
        self.password = password
        self.role = role
        self.hash_function = HashFunction()
    
    def encrypt_password(self, plain_password: str) -> str:
        """Encrypt password using SHA256"""
        return self.hash_function.get_hash_value(plain_password)
    
    def verify_password(self, plain_password: str) -> bool:
        """Verify if provided password matches stored hash"""
        return self.hash_function.verify_password(plain_password, self.password)
    
    def to_dict(self) -> Dict:
        """Convert login user to dictionary"""
        return {
            'user_id': self.user_id,
            'password': self.password,
            'role': self.role
        }
    
    @staticmethod
    def from_dict(data: Dict) -> 'LoginUser':
        """Create login user from dictionary"""
        user = LoginUser(data['user_id'], '', data['role'])
        user.password = data['password']
        return user


# ==================== Data Manager ====================
class DataManager:
    """Handles CSV file operations for all entities"""
    
    def __init__(self, data_dir: str = "."):
        self.data_dir = data_dir
        self.students_file = os.path.join(data_dir, "students.csv")
        self.courses_file = os.path.join(data_dir, "courses.csv")
        self.professors_file = os.path.join(data_dir, "professors.csv")
        self.login_file = os.path.join(data_dir, "login.csv")
        self._initialize_files()
    
    def _initialize_files(self):
        """Create CSV files with headers if they don't exist"""
        if not os.path.exists(self.students_file):
            with open(self.students_file, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=['email_address', 'first_name', 'last_name', 
                                                       'course_id', 'grade', 'marks'])
                writer.writeheader()
        
        if not os.path.exists(self.courses_file):
            with open(self.courses_file, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=['course_id', 'course_name', 'description', 'credits'])
                writer.writeheader()
        
        if not os.path.exists(self.professors_file):
            with open(self.professors_file, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=['professor_id', 'name', 'rank', 'course_ids'])
                writer.writeheader()
        
        if not os.path.exists(self.login_file):
            with open(self.login_file, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=['user_id', 'password', 'role'])
                writer.writeheader()
    
    def load_students(self) -> List[Student]:
        """Load all students from CSV"""
        students = []
        try:
            with open(self.students_file, 'r') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    students.append(Student.from_dict(row))
        except FileNotFoundError:
            pass
        return students
    
    def save_students(self, students: List[Student]):
        """Save all students to CSV"""
        with open(self.students_file, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['email_address', 'first_name', 'last_name', 
                                                   'course_id', 'grade', 'marks'])
            writer.writeheader()
            for student in students:
                writer.writerow(student.to_dict())
    
    def load_courses(self) -> List[Course]:
        """Load all courses from CSV"""
        courses = []
        try:
            with open(self.courses_file, 'r') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    courses.append(Course.from_dict(row))
        except FileNotFoundError:
            pass
        return courses
    
    def save_courses(self, courses: List[Course]):
        """Save all courses to CSV"""
        with open(self.courses_file, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['course_id', 'course_name', 'description', 'credits'])
            writer.writeheader()
            for course in courses:
                writer.writerow(course.to_dict())
    
    def load_professors(self) -> List[Professor]:
        """Load all professors from CSV"""
        professors = []
        try:
            with open(self.professors_file, 'r') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    professors.append(Professor.from_dict(row))
        except FileNotFoundError:
            pass
        return professors
    
    def save_professors(self, professors: List[Professor]):
        """Save all professors to CSV"""
        with open(self.professors_file, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['professor_id', 'name', 'rank', 'course_ids'])
            writer.writeheader()
            for professor in professors:
                writer.writerow(professor.to_dict())
    
    def load_login_users(self) -> List[LoginUser]:
        """Load all login users from CSV"""
        users = []
        try:
            with open(self.login_file, 'r') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    users.append(LoginUser.from_dict(row))
        except FileNotFoundError:
            pass
        return users
    
    def save_login_users(self, users: List[LoginUser]):
        """Save all login users to CSV"""
        with open(self.login_file, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['user_id', 'password', 'role'])
            writer.writeheader()
            for user in users:
                writer.writerow(user.to_dict())


# ==================== CheckMyGrade Application ====================
class CheckMyGradeApp:
    """Main application class managing all operations"""
    
    def __init__(self, data_dir: str = "."):
        self.data_manager = DataManager(data_dir)
        self.students = []
        self.courses = []
        self.professors = []
        self.login_users = []
        self.current_user = None
        self.load_all_data()
    
    def load_all_data(self):
        """Load all data from CSV files"""
        self.students = self.data_manager.load_students()
        self.courses = self.data_manager.load_courses()
        self.professors = self.data_manager.load_professors()
        self.login_users = self.data_manager.load_login_users()
    
    def save_all_data(self):
        """Save all data to CSV files"""
        self.data_manager.save_students(self.students)
        self.data_manager.save_courses(self.courses)
        self.data_manager.save_professors(self.professors)
        self.data_manager.save_login_users(self.login_users)
    
    def register_user(self, user_id: str, plain_password: str, role: str) -> bool:
        """Register a new user with encrypted password"""
        for user in self.login_users:
            if user.user_id == user_id:
                print(f"User {user_id} already exists!")
                return False
        
        new_user = LoginUser(user_id, '', role)
        new_user.password = new_user.encrypt_password(plain_password)
        self.login_users.append(new_user)
        self.data_manager.save_login_users(self.login_users)
        print(f"User {user_id} registered successfully!")
        return True
    
    def login(self, user_id: str, plain_password: str) -> bool:
        """Authenticate user"""
        for user in self.login_users:
            if user.user_id == user_id:
                if user.verify_password(plain_password):
                    self.current_user = user
                    print(f"Login successful! Welcome {user_id}")
                    return True
                else:
                    print("Incorrect password!")
                    return False
        print("User not found!")
        return False
    
    def change_password(self, user_id: str, old_password: str, new_password: str) -> bool:
        """Change user password"""
        for user in self.login_users:
            if user.user_id == user_id:
                if user.verify_password(old_password):
                    user.password = user.encrypt_password(new_password)
                    self.data_manager.save_login_users(self.login_users)
                    print("Password changed successfully!")
                    return True
                else:
                    print("Incorrect old password!")
                    return False
        print("User not found!")
        return False
    
    def add_student(self, email: str, first_name: str, last_name: str, 
                   course_id: str = "", marks: float = 0.0) -> bool:
        """Add a new student"""
        for student in self.students:
            if student.email_address == email and student.course_id == course_id:
                print(f"Student {email} already enrolled in {course_id}!")
                return False
        
        grade = Grades.get_letter_grade(marks) if marks > 0 else ""
        new_student = Student(email, first_name, last_name, course_id, grade, marks)
        self.students.append(new_student)
        self.data_manager.save_students(self.students)
        print(f"Student {email} added successfully!")
        return True
    
    def delete_student(self, email: str, course_id: str = None) -> bool:
        """Delete a student record"""
        initial_count = len(self.students)
        if course_id:
            self.students = [s for s in self.students 
                           if not (s.email_address == email and s.course_id == course_id)]
        else:
            self.students = [s for s in self.students if s.email_address != email]
        
        if len(self.students) < initial_count:
            self.data_manager.save_students(self.students)
            print(f"Student record(s) deleted successfully!")
            return True
        else:
            print("Student not found!")
            return False
    
    def update_student(self, email: str, course_id: str, marks: float = None, 
                      first_name: str = None, last_name: str = None) -> bool:
        """Update student record"""
        for student in self.students:
            if student.email_address == email and student.course_id == course_id:
                if marks is not None:
                    student.marks = marks
                    student.grade = Grades.get_letter_grade(marks)
                if first_name:
                    student.first_name = first_name
                if last_name:
                    student.last_name = last_name
                self.data_manager.save_students(self.students)
                print(f"Student {email} updated successfully!")
                return True
        print("Student record not found!")
        return False
    
    def search_students(self, query: str, search_field: str = 'email') -> List[Student]:
        """Search students by field"""
        start_time = time.time()
        results = []
        
        for student in self.students:
            if search_field == 'email' and query.lower() in student.email_address.lower():
                results.append(student)
            elif search_field == 'name' and (query.lower() in student.first_name.lower() 
                                            or query.lower() in student.last_name.lower()):
                results.append(student)
            elif search_field == 'course' and query.upper() == student.course_id.upper():
                results.append(student)
        
        end_time = time.time()
        search_time = end_time - start_time
        print(f"Search completed in {search_time:.6f} seconds. Found {len(results)} results.")
        return results
    
    def sort_students(self, sort_by: str = 'email', ascending: bool = True) -> List[Student]:
        """Sort students by specified field"""
        start_time = time.time()
        
        if sort_by == 'email':
            sorted_students = sorted(self.students, key=lambda s: s.email_address, reverse=not ascending)
        elif sort_by == 'name':
            sorted_students = sorted(self.students, key=lambda s: (s.first_name, s.last_name), 
                                   reverse=not ascending)
        elif sort_by == 'marks':
            sorted_students = sorted(self.students, key=lambda s: s.marks, reverse=not ascending)
        elif sort_by == 'grade':
            sorted_students = sorted(self.students, key=lambda s: s.grade, reverse=not ascending)
        else:
            sorted_students = self.students
        
        end_time = time.time()
        sort_time = end_time - start_time
        print(f"Sorting completed in {sort_time:.6f} seconds.")
        return sorted_students
    
    def display_students(self, students: List[Student] = None):
        """Display student records"""
        students_to_display = students if students is not None else self.students
        
        if not students_to_display:
            print("No student records found.")
            return
        
        print("\n" + "="*100)
        print(f"{'Email':<30} {'Name':<25} {'Course':<30} {'Grade':<8} {'Marks':<8}")
        print("="*100)
        for student in students_to_display:
            full_name = f"{student.first_name} {student.last_name}"
            print(f"{student.email_address:<30} {full_name:<25} {student.course_id:<30} "
                  f"{student.grade:<8} {student.marks:<8.2f}")
        print("="*100)
    
    def check_my_grades(self, email: str):
        """Display grades for a specific student"""
        student_records = [s for s in self.students if s.email_address == email]
        if student_records:
            print(f"\nGrades for {email}:")
            self.display_students(student_records)
        else:
            print(f"No records found for {email}")
    
    def add_course(self, course_id: str, course_name: str, description: str = "", 
                  credits: int = 3) -> bool:
        """Add a new course"""
        for course in self.courses:
            if course.course_id == course_id:
                print(f"Course {course_id} already exists!")
                return False
        
        new_course = Course(course_id, course_name, description, credits)
        self.courses.append(new_course)
        self.data_manager.save_courses(self.courses)
        print(f"Course {course_id} added successfully!")
        return True
    
    def delete_course(self, course_id: str) -> bool:
        """Delete a course"""
        initial_count = len(self.courses)
        self.courses = [c for c in self.courses if c.course_id != course_id]
        
        if len(self.courses) < initial_count:
            self.data_manager.save_courses(self.courses)
            print(f"Course {course_id} deleted successfully!")
            return True
        else:
            print("Course not found!")
            return False
    
    def update_course(self, course_id: str, course_name: str = None, 
                     description: str = None, credits: int = None) -> bool:
        """Update course information"""
        for course in self.courses:
            if course.course_id == course_id:
                if course_name:
                    course.course_name = course_name
                if description:
                    course.description = description
                if credits:
                    course.credits = credits
                self.data_manager.save_courses(self.courses)
                print(f"Course {course_id} updated successfully!")
                return True
        print("Course not found!")
        return False
    
    def display_courses(self):
        """Display all courses"""
        if not self.courses:
            print("No courses found.")
            return
        
        print("\n" + "="*130)
        print(f"{'Course ID':<12} {'Course Name':<45} {'Credits':<10} {'Description':<50}")
        print("="*130)
        for course in self.courses:
            print(f"{course.course_id:<12} {course.course_name:<45} {course.credits:<10} "
                  f"{course.description:<50}")
        print("="*130)
    
    def add_professor(self, professor_id: str, name: str, rank: str, 
                     course_ids: List[str] = None) -> bool:
        """Add a new professor"""
        for prof in self.professors:
            if prof.professor_id == professor_id:
                print(f"Professor {professor_id} already exists!")
                return False
        
        new_professor = Professor(professor_id, name, rank, course_ids or [])
        self.professors.append(new_professor)
        self.data_manager.save_professors(self.professors)
        print(f"Professor {professor_id} added successfully!")
        return True
    
    def delete_professor(self, professor_id: str) -> bool:
        """Delete a professor"""
        initial_count = len(self.professors)
        self.professors = [p for p in self.professors if p.professor_id != professor_id]
        
        if len(self.professors) < initial_count:
            self.data_manager.save_professors(self.professors)
            print(f"Professor {professor_id} deleted successfully!")
            return True
        else:
            print("Professor not found!")
            return False
    
    def update_professor(self, professor_id: str, name: str = None, rank: str = None, 
                        course_ids: List[str] = None) -> bool:
        """Update professor information"""
        for prof in self.professors:
            if prof.professor_id == professor_id:
                if name:
                    prof.name = name
                if rank:
                    prof.rank = rank
                if course_ids is not None:
                    prof.course_ids = course_ids
                self.data_manager.save_professors(self.professors)
                print(f"Professor {professor_id} updated successfully!")
                return True
        print("Professor not found!")
        return False
    
    def display_professors(self):
        """Display all professors"""
        if not self.professors:
            print("No professors found.")
            return
        
        print("\n" + "="*120)
        print(f"{'Professor ID':<30} {'Name':<25} {'Rank':<20} {'Courses':<40}")
        print("="*120)
        for prof in self.professors:
            courses_str = ', '.join(prof.course_ids) if prof.course_ids else "None"
            print(f"{prof.professor_id:<30} {prof.name:<25} {prof.rank:<20} {courses_str:<40}")
        print("="*120)
    
    def show_course_details_by_professor(self, professor_id: str):
        """Show courses taught by a specific professor"""
        for prof in self.professors:
            if prof.professor_id == professor_id:
                print(f"\nCourses taught by {prof.name}:")
                for course_id in prof.course_ids:
                    course = next((c for c in self.courses if c.course_id == course_id), None)
                    if course:
                        print(f"  - {course.course_id}: {course.course_name}")
                return
        print("Professor not found!")
    
    def get_course_statistics(self, course_id: str) -> Dict:
        """Calculate statistics for a course"""
        course_students = [s for s in self.students if s.course_id == course_id]
        
        if not course_students:
            print(f"No students enrolled in {course_id}")
            return {}
        
        marks_list = [s.marks for s in course_students]
        avg_score = sum(marks_list) / len(marks_list)
        
        sorted_marks = sorted(marks_list)
        n = len(sorted_marks)
        if n % 2 == 0:
            median_score = (sorted_marks[n//2 - 1] + sorted_marks[n//2]) / 2
        else:
            median_score = sorted_marks[n//2]
        
        max_score = max(marks_list)
        min_score = min(marks_list)
        
        stats = {
            'course_id': course_id,
            'total_students': len(course_students),
            'average': avg_score,
            'median': median_score,
            'max': max_score,
            'min': min_score
        }
        
        return stats
    
    def display_course_statistics(self, course_id: str):
        """Display statistics for a course"""
        stats = self.get_course_statistics(course_id)
        if stats:
            print(f"\n=== Statistics for {course_id} ===")
            print(f"Total Students: {stats['total_students']}")
            print(f"Average Score: {stats['average']:.2f}")
            print(f"Median Score: {stats['median']:.2f}")
            print(f"Highest Score: {stats['max']:.2f}")
            print(f"Lowest Score: {stats['min']:.2f}")
    
    def generate_student_report(self, email: str):
        """Generate report for a specific student"""
        student_records = [s for s in self.students if s.email_address == email]
        
        if not student_records:
            print(f"No records found for {email}")
            return
        
        print(f"\n{'='*90}")
        print(f"STUDENT GRADE REPORT")
        print(f"{'='*90}")
        print(f"Student: {student_records[0].first_name} {student_records[0].last_name}")
        print(f"Email: {email}")
        print(f"\n{'Course ID':<12} {'Course Name':<45} {'Grade':<10} {'Marks':<10}")
        print(f"{'-'*90}")
        
        total_credits = 0
        total_marks = 0
        
        for record in student_records:
            course = next((c for c in self.courses if c.course_id == record.course_id), None)
            course_name = course.course_name if course else "Unknown"
            print(f"{record.course_id:<12} {course_name:<45} {record.grade:<10} {record.marks:<10.2f}")
            if course:
                total_credits += course.credits
                total_marks += record.marks
        
        if len(student_records) > 0:
            gpa = total_marks / len(student_records)
            print(f"{'-'*90}")
            print(f"Overall GPA: {gpa:.2f}")
        print(f"{'='*90}")
    
    def generate_course_report(self, course_id: str):
        """Generate report for a specific course"""
        course_students = [s for s in self.students if s.course_id == course_id]
        course = next((c for c in self.courses if c.course_id == course_id), None)
        
        if not course:
            print(f"Course {course_id} not found!")
            return
        
        print(f"\n{'='*90}")
        print(f"COURSE GRADE REPORT")
        print(f"{'='*90}")
        print(f"Course: {course.course_name} ({course_id})")
        print(f"Credits: {course.credits}")
        print(f"Total Students: {len(course_students)}")
        
        if course_students:
            print(f"\n{'Email':<30} {'Name':<25} {'Grade':<10} {'Marks':<10}")
            print(f"{'-'*90}")
            for student in sorted(course_students, key=lambda s: s.marks, reverse=True):
                full_name = f"{student.first_name} {student.last_name}"
                print(f"{student.email_address:<30} {full_name:<25} {student.grade:<10} {student.marks:<10.2f}")
            
            self.display_course_statistics(course_id)
        print(f"{'='*90}")
    
    def generate_professor_report(self, professor_id: str):
        """Generate report for a specific professor"""
        professor = next((p for p in self.professors if p.professor_id == professor_id), None)
        
        if not professor:
            print(f"Professor {professor_id} not found!")
            return
        
        print(f"\n{'='*90}")
        print(f"PROFESSOR TEACHING REPORT")
        print(f"{'='*90}")
        print(f"Professor: {professor.name}")
        print(f"Email: {professor_id}")
        print(f"Rank: {professor.rank}")
        print(f"\nCourses Taught:")
        
        for course_id in professor.course_ids:
            course = next((c for c in self.courses if c.course_id == course_id), None)
            if course:
                course_students = [s for s in self.students if s.course_id == course_id]
                print(f"\n  {course_id}: {course.course_name}")
                print(f"  Enrolled Students: {len(course_students)}")
                if course_students:
                    avg_marks = sum(s.marks for s in course_students) / len(course_students)
                    print(f"  Average Score: {avg_marks:.2f}")
        print(f"{'='*90}")


# ==================== INTERACTIVE CLI MENU ====================
class CheckMyGradeMenu:
    """Interactive menu system for CheckMyGrade application"""
    
    def __init__(self):
        self.app = CheckMyGradeApp()
        self.current_user = None
    
    def display_main_menu(self):
        """Display main menu"""
        print("\n" + "="*60)
        print("CheckMyGrade Application - Main Menu")
        print("="*60)
        print("1. Register User")
        print("2. Login")
        print("3. View Courses")
        print("4. Exit")
        print("="*60)
    
    def display_student_menu(self):
        """Display student menu after login"""
        print("\n" + "="*60)
        print(f"Student Menu - {self.current_user.user_id}")
        print("="*60)
        print("1. Check My Grades")
        print("2. View All Courses")
        print("3. Logout")
        print("="*60)
    
    def display_professor_menu(self):
        """Display professor menu after login"""
        print("\n" + "="*60)
        print(f"Professor Menu - {self.current_user.user_id}")
        print("="*60)
        print("1. Add Student")
        print("2. View Course Details")
        print("3. Generate Course Report")
        print("4. View Course Statistics")
        print("5. Search Students")
        print("6. Sort Students")
        print("7. View All Students")
        print("8. Logout")
        print("="*60)
    
    def register_user_menu(self):
        """Handle user registration"""
        print("\n--- User Registration ---")
        user_id = input("Enter email address: ").strip()
        password = input("Enter password: ").strip()
        
        print("Select role:")
        print("1. Student")
        print("2. Professor")
        role_choice = input("Enter choice (1 or 2): ").strip()
        
        role = "student" if role_choice == "1" else "professor"
        
        if self.app.register_user(user_id, password, role):
            print(f"✓ {user_id} registered successfully as {role}!")
        else:
            print("✗ Registration failed!")
    
    def login_menu(self):
        """Handle user login"""
        print("\n--- User Login ---")
        user_id = input("Enter email address: ").strip()
        password = input("Enter password: ").strip()
        
        if self.app.login(user_id, password):
            self.current_user = self.app.current_user
            return True
        else:
            print("✗ Login failed!")
            return False
    
    def student_menu_handler(self):
        """Handle student menu operations"""
        while True:
            self.display_student_menu()
            choice = input("Enter your choice (1-3): ").strip()
            
            if choice == "1":
                self.app.check_my_grades(self.current_user.user_id)
            
            elif choice == "2":
                self.app.display_courses()
            
            elif choice == "3":
                print("Logging out...")
                self.current_user = None
                self.app.current_user = None
                break
            
            else:
                print("✗ Invalid choice! Please try again.")
            
            input("\nPress Enter to continue...")
    
    def professor_menu_handler(self):
        """Handle professor menu operations"""
        while True:
            self.display_professor_menu()
            choice = input("Enter your choice (1-8): ").strip()
            
            if choice == "1":
                self.add_student_menu()
            
            elif choice == "2":
                course_id = input("Enter course ID: ").strip()
                self.app.show_course_details_by_professor(course_id)
            
            elif choice == "3":
                course_id = input("Enter course ID: ").strip()
                self.app.generate_course_report(course_id)
            
            elif choice == "4":
                course_id = input("Enter course ID: ").strip()
                self.app.display_course_statistics(course_id)
            
            elif choice == "5":
                self.search_students_menu()
            
            elif choice == "6":
                self.sort_students_menu()
            
            elif choice == "7":
                self.app.display_students()
            
            elif choice == "8":
                print("Logging out...")
                self.current_user = None
                self.app.current_user = None
                break
            
            else:
                print("✗ Invalid choice! Please try again.")
            
            input("\nPress Enter to continue...")
    
    def add_student_menu(self):
        """Menu to add a student"""
        print("\n--- Add Student ---")
        email = input("Enter student email: ").strip()
        first_name = input("Enter first name: ").strip()
        last_name = input("Enter last name: ").strip()
        course_id = input("Enter course ID (DATA200/DATA202/DATA226): ").strip()
        
        try:
            marks = float(input("Enter marks (0-100): ").strip())
            if 0 <= marks <= 100:
                self.app.add_student(email, first_name, last_name, course_id, marks)
            else:
                print("✗ Marks must be between 0 and 100!")
        except ValueError:
            print("✗ Invalid marks format!")
    
    def search_students_menu(self):
        """Menu to search students"""
        print("\n--- Search Students ---")
        print("Search by:")
        print("1. Email")
        print("2. Name")
        print("3. Course")
        search_choice = input("Enter choice (1-3): ").strip()
        
        if search_choice == "1":
            query = input("Enter email: ").strip()
            results = self.app.search_students(query, "email")
            self.app.display_students(results)
        
        elif search_choice == "2":
            query = input("Enter name: ").strip()
            results = self.app.search_students(query, "name")
            self.app.display_students(results)
        
        elif search_choice == "3":
            query = input("Enter course ID: ").strip()
            results = self.app.search_students(query, "course")
            self.app.display_students(results)
        
        else:
            print("✗ Invalid choice!")
    
    def sort_students_menu(self):
        """Menu to sort students"""
        print("\n--- Sort Students ---")
        print("Sort by:")
        print("1. Email")
        print("2. Name")
        print("3. Marks")
        print("4. Grade")
        sort_choice = input("Enter choice (1-4): ").strip()
        
        sort_field = {
            "1": "email",
            "2": "name",
            "3": "marks",
            "4": "grade"
        }.get(sort_choice)
        
        if sort_field:
            print("Sort order:")
            print("1. Ascending")
            print("2. Descending")
            order_choice = input("Enter choice (1 or 2): ").strip()
            ascending = order_choice == "1"
            
            results = self.app.sort_students(sort_field, ascending)
            self.app.display_students(results)
        else:
            print("✗ Invalid choice!")
    
    def run(self):
        """Main application loop"""
        print("\n" + "="*60)
        print("Welcome to CheckMyGrade Application")
        print("="*60)
        
        while True:
            self.display_main_menu()
            choice = input("Enter your choice (1-4): ").strip()
            
            if choice == "1":
                self.register_user_menu()
            
            elif choice == "2":
                if self.login_menu():
                    if self.current_user.role == "student":
                        self.student_menu_handler()
                    elif self.current_user.role == "professor":
                        self.professor_menu_handler()
            
            elif choice == "3":
                self.app.display_courses()
            
            elif choice == "4":
                print("\n✓ Thank you for using CheckMyGrade!")
                print("Goodbye!\n")
                break
            
            else:
                print("✗ Invalid choice! Please try again.")
            
            input("\nPress Enter to continue...")


# ==================== Main Function ====================
def main():
    """Main function to run the interactive application"""
    menu = CheckMyGradeMenu()
    
    print("\nInitializing sample data...")
    menu.app.add_course("DATA200", "DATA 200 - Computational Programming", "Introduction to computational programming", 3)
    menu.app.add_course("DATA202", "DATA 202 - Mathematics for Data Intelligence", "Mathematical foundations for data science", 3)
    menu.app.add_course("DATA226", "DATA 226 - Data Warehousing", "Data warehouse design and implementation", 4)
    
    menu.app.add_professor("prof1@sjsu.edu", "Professor Paramdeep Saini", "Senior Professor", ["DATA200"])
    menu.app.add_professor("prof2@sjsu.edu", "Eduardo Chan", "Associate Professor", ["DATA202"])
    menu.app.add_professor("prof3@sjsu.edu", "Professor Keeyong Han", "Associate Professor", ["DATA226"])
    
    menu.app.register_user("student1@sjsu.edu", "password123", "student")
    menu.app.register_user("prof1@sjsu.edu", "profpass456", "professor")
    
    menu.app.add_student("student1@sjsu.edu", "Danish", "Waseem", "DATA200", 95.5)
    menu.app.add_student("student1@sjsu.edu", "Danish", "Waseem", "DATA202", 88.0)
    menu.app.add_student("student2@sjsu.edu", "Kavan", "Kumar", "DATA200", 92.0)
    menu.app.add_student("student3@sjsu.edu", "Rohil", "S", "DATA226", 85.5)
    
    print("✓ Sample data initialized!\n")
    print("Sample Login Credentials:")
    print("  Student: student1@sjsu.edu / password123")
    print("  Professor: prof1@sjsu.edu / profpass456\n")
    
    menu.run()


if __name__ == "__main__":
    main()
