import unittest
import os
import time
import random
from checkmygrade_v2 import (
    CheckMyGradeApp, Student, Course, Professor, LoginUser, 
    Grades, HashFunction, DataManager
)


class TestCheckMyGradeApp(unittest.TestCase):
    """Comprehensive unit tests for CheckMyGrade application"""

    @classmethod
    def setUpClass(cls):
        """Set up test environment once for all tests"""
        cls.test_dir = "test_data"
        if not os.path.exists(cls.test_dir):
            os.makedirs(cls.test_dir)

    def setUp(self):
        """Set up test fixtures before each test"""
        self.app = CheckMyGradeApp(self.test_dir)

    def tearDown(self):
        """Clean up after each test"""
        # Clean up test data files
        for filename in ['students.csv', 'courses.csv', 'professors.csv', 'login.csv']:
            filepath = os.path.join(self.test_dir, filename)
            if os.path.exists(filepath):
                os.remove(filepath)

    @classmethod
    def tearDownClass(cls):
        """Clean up test environment after all tests"""
        if os.path.exists(cls.test_dir):
            os.rmdir(cls.test_dir)

    # ========== Hash Function Tests ==========
    def test_hash_function(self):
        """Test password hashing functionality"""
        hash_func = HashFunction()
        password = "testPassword123"

        # Test SHA256 hashing
        hash1 = hash_func.get_hash_value(password)
        hash2 = hash_func.get_hash_value(password)

        # Same password should produce same hash
        self.assertEqual(hash1, hash2)

        # Hash should be 64 characters (SHA256)
        self.assertEqual(len(hash1), 64)

        # Different passwords should produce different hashes
        different_hash = hash_func.get_hash_value("differentPassword")
        self.assertNotEqual(hash1, different_hash)

    def test_password_verification(self):
        """Test password verification"""
        hash_func = HashFunction()
        password = "mySecurePass"
        hashed = hash_func.get_hash_value(password)

        # Correct password should verify
        self.assertTrue(hash_func.verify_password(password, hashed))

        # Incorrect password should not verify
        self.assertFalse(hash_func.verify_password("wrongPassword", hashed))

    # ========== Grade Tests ==========
    def test_letter_grade_conversion(self):
        """Test marks to letter grade conversion"""
        self.assertEqual(Grades.get_letter_grade(98), 'A+')
        self.assertEqual(Grades.get_letter_grade(95), 'A')
        self.assertEqual(Grades.get_letter_grade(90), 'A-')
        self.assertEqual(Grades.get_letter_grade(85), 'B')
        self.assertEqual(Grades.get_letter_grade(75), 'C')
        self.assertEqual(Grades.get_letter_grade(65), 'D')
        self.assertEqual(Grades.get_letter_grade(55), 'F')

    # ========== Course Tests ==========
    def test_add_course(self):
        """Test adding a new course"""
        result = self.app.add_course("TEST101", "Test Course", "A test course", 3)
        self.assertTrue(result)
        self.assertEqual(len(self.app.courses), 1)
        self.assertEqual(self.app.courses[0].course_id, "TEST101")

    def test_add_duplicate_course(self):
        """Test adding a duplicate course"""
        self.app.add_course("TEST101", "Test Course", "A test course", 3)
        result = self.app.add_course("TEST101", "Another Course", "Duplicate", 3)
        self.assertFalse(result)
        self.assertEqual(len(self.app.courses), 1)

    def test_delete_course(self):
        """Test deleting a course"""
        self.app.add_course("TEST101", "Test Course", "A test course", 3)
        result = self.app.delete_course("TEST101")
        self.assertTrue(result)
        self.assertEqual(len(self.app.courses), 0)

    def test_delete_nonexistent_course(self):
        """Test deleting a non-existent course"""
        result = self.app.delete_course("NONEXIST")
        self.assertFalse(result)

    def test_update_course(self):
        """Test updating course information"""
        self.app.add_course("TEST101", "Test Course", "A test course", 3)
        result = self.app.update_course("TEST101", course_name="Updated Course", credits=4)
        self.assertTrue(result)
        self.assertEqual(self.app.courses[0].course_name, "Updated Course")
        self.assertEqual(self.app.courses[0].credits, 4)

    # ========== Professor Tests ==========
    def test_add_professor(self):
        """Test adding a new professor"""
        result = self.app.add_professor("prof@test.edu", "Dr. Test", "Professor", ["TEST101"])
        self.assertTrue(result)
        self.assertEqual(len(self.app.professors), 1)

    def test_delete_professor(self):
        """Test deleting a professor"""
        self.app.add_professor("prof@test.edu", "Dr. Test", "Professor", ["TEST101"])
        result = self.app.delete_professor("prof@test.edu")
        self.assertTrue(result)
        self.assertEqual(len(self.app.professors), 0)

    def test_update_professor(self):
        """Test updating professor information"""
        self.app.add_professor("prof@test.edu", "Dr. Test", "Professor", ["TEST101"])
        result = self.app.update_professor("prof@test.edu", rank="Senior Professor")
        self.assertTrue(result)
        self.assertEqual(self.app.professors[0].rank, "Senior Professor")

    # ========== Student Tests ==========
    def test_add_student(self):
        """Test adding a new student"""
        result = self.app.add_student("student@test.edu", "John", "Doe", "TEST101", 95.0)
        self.assertTrue(result)
        self.assertEqual(len(self.app.students), 1)
        self.assertEqual(self.app.students[0].grade, 'A')

    def test_delete_student(self):
        """Test deleting a student"""
        self.app.add_student("student@test.edu", "John", "Doe", "TEST101", 95.0)
        result = self.app.delete_student("student@test.edu", "TEST101")
        self.assertTrue(result)
        self.assertEqual(len(self.app.students), 0)

    def test_update_student(self):
        """Test updating student record"""
        self.app.add_student("student@test.edu", "John", "Doe", "TEST101", 95.0)
        result = self.app.update_student("student@test.edu", "TEST101", marks=88.0)
        self.assertTrue(result)
        self.assertEqual(self.app.students[0].marks, 88.0)
        self.assertEqual(self.app.students[0].grade, 'B+')

    def test_add_1000_students(self):
        """Test adding 1000+ student records for performance testing"""
        print("\n\nAdding 1000 student records...")
        start_time = time.time()

        # Add a course first
        self.app.add_course("TEST101", "Test Course", "Performance test", 3)

        # Add 1000 students
        for i in range(1000):
            email = f"student{i}@test.edu"
            marks = random.uniform(60, 100)
            self.app.add_student(email, f"Student{i}", "Test", "TEST101", marks)

        end_time = time.time()
        duration = end_time - start_time

        self.assertEqual(len(self.app.students), 1000)
        print(f"Successfully added 1000 students in {duration:.4f} seconds")

    def test_search_students_performance(self):
        """Test search performance with large dataset"""
        print("\n\nTesting search performance with 1000 records...")

        # Add course and 1000 students
        self.app.add_course("TEST101", "Test Course", "Performance test", 3)
        for i in range(1000):
            email = f"student{i}@test.edu"
            marks = random.uniform(60, 100)
            self.app.add_student(email, f"Student{i}", "Test", "TEST101", marks)

        # Test search by email
        start_time = time.time()
        results = self.app.search_students("student500", "email")
        end_time = time.time()
        search_time = end_time - start_time

        self.assertGreater(len(results), 0)
        print(f"Search by email completed in {search_time:.6f} seconds")

        # Test search by course
        start_time = time.time()
        results = self.app.search_students("TEST101", "course")
        end_time = time.time()
        search_time = end_time - start_time

        self.assertEqual(len(results), 1000)
        print(f"Search by course completed in {search_time:.6f} seconds")

    def test_sort_students_performance(self):
        """Test sorting performance with large dataset"""
        print("\n\nTesting sort performance with 1000 records...")

        # Add course and 1000 students
        self.app.add_course("TEST101", "Test Course", "Performance test", 3)
        for i in range(1000):
            email = f"student{i}@test.edu"
            marks = random.uniform(60, 100)
            self.app.add_student(email, f"Student{i}", "Test", "TEST101", marks)

        # Test sort by email (ascending)
        start_time = time.time()
        sorted_students = self.app.sort_students("email", ascending=True)
        end_time = time.time()
        sort_time = end_time - start_time

        self.assertEqual(len(sorted_students), 1000)
        print(f"Sort by email (ascending) completed in {sort_time:.6f} seconds")

        # Test sort by marks (descending)
        start_time = time.time()
        sorted_students = self.app.sort_students("marks", ascending=False)
        end_time = time.time()
        sort_time = end_time - start_time

        self.assertEqual(len(sorted_students), 1000)
        # Verify sorting is correct
        self.assertGreaterEqual(sorted_students[0].marks, sorted_students[-1].marks)
        print(f"Sort by marks (descending) completed in {sort_time:.6f} seconds")

    # ========== Authentication Tests ==========
    def test_register_user(self):
        """Test user registration with encrypted password"""
        result = self.app.register_user("newuser@test.edu", "password123", "student")
        self.assertTrue(result)
        self.assertEqual(len(self.app.login_users), 1)

        # Verify password is encrypted (not plain text)
        self.assertNotEqual(self.app.login_users[0].password, "password123")

    def test_login_success(self):
        """Test successful login"""
        self.app.register_user("user@test.edu", "password123", "student")
        result = self.app.login("user@test.edu", "password123")
        self.assertTrue(result)
        self.assertIsNotNone(self.app.current_user)

    def test_login_failure(self):
        """Test failed login with wrong password"""
        self.app.register_user("user@test.edu", "password123", "student")
        result = self.app.login("user@test.edu", "wrongpassword")
        self.assertFalse(result)
        self.assertIsNone(self.app.current_user)

    def test_change_password(self):
        """Test password change functionality"""
        self.app.register_user("user@test.edu", "oldpass123", "student")
        result = self.app.change_password("user@test.edu", "oldpass123", "newpass456")
        self.assertTrue(result)

        # Verify new password works
        login_result = self.app.login("user@test.edu", "newpass456")
        self.assertTrue(login_result)

    # ========== Statistics Tests ==========
    def test_course_statistics(self):
        """Test course statistics calculation"""
        # Add course and students
        self.app.add_course("TEST101", "Test Course", "Stats test", 3)
        self.app.add_student("s1@test.edu", "S1", "Test", "TEST101", 90.0)
        self.app.add_student("s2@test.edu", "S2", "Test", "TEST101", 80.0)
        self.app.add_student("s3@test.edu", "S3", "Test", "TEST101", 70.0)

        stats = self.app.get_course_statistics("TEST101")

        self.assertEqual(stats['total_students'], 3)
        self.assertEqual(stats['average'], 80.0)
        self.assertEqual(stats['median'], 80.0)
        self.assertEqual(stats['max'], 90.0)
        self.assertEqual(stats['min'], 70.0)

    # ========== Data Persistence Tests ==========
    def test_data_persistence(self):
        """Test that data persists across application restarts"""
        # Add data
        self.app.add_course("TEST101", "Test Course", "Persistence test", 3)
        self.app.add_student("student@test.edu", "John", "Doe", "TEST101", 95.0)
        self.app.save_all_data()

        # Create new app instance (simulating restart)
        new_app = CheckMyGradeApp(self.test_dir)

        # Verify data was loaded
        self.assertEqual(len(new_app.courses), 1)
        self.assertEqual(len(new_app.students), 1)
        self.assertEqual(new_app.courses[0].course_id, "TEST101")
        self.assertEqual(new_app.students[0].email_address, "student@test.edu")


def run_tests():
    """Run all tests and generate report"""
    print("="*70)
    print("CheckMyGrade Application - Unit Test Suite")
    print("="*70)

    # Create test suite
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestCheckMyGradeApp)

    # Run tests with verbosity
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Print summary
    print("\n" + "="*70)
    print("Test Summary")
    print("="*70)
    print(f"Tests Run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("="*70)

    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    exit(0 if success else 1)
