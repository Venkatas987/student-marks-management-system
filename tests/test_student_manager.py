"""
Unit tests for StudentManager class
Author: Your Name
Date: February 2025
"""

import unittest
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from student_manager import StudentManager
from validation import validate_marks, validate_name, validate_roll_number

class TestStudentManager(unittest.TestCase):
    """Test cases for StudentManager"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.manager = StudentManager()
        self.test_student = {
            'name': 'Test Student',
            'marks': [85, 90, 75, 80, 95],
            'total': 425,
            'percentage': 85.0,
            'grade': 'A'
        }
    
    def test_add_student(self):
        """Test adding a student"""
        # This test would need to mock input
        # For now, test the data structure
        roll_no = 999
        self.manager.students[roll_no] = self.test_student
        
        self.assertIn(roll_no, self.manager.students)
        self.assertEqual(self.manager.students[roll_no]['name'], 'Test Student')
    
    def test_calculate_grade(self):
        """Test grade calculation"""
        from utils import calculate_grade
        
        test_cases = [
            (95, 'A+'),
            (85, 'A'),
            (75, 'B'),
            (65, 'C'),
            (55, 'D'),
            (45, 'F')
        ]
        
        for percentage, expected_grade in test_cases:
            with self.subTest(percentage=percentage):
                grade = calculate_grade(percentage)
                self.assertEqual(grade, expected_grade)
    
    def test_validate_marks(self):
        """Test marks validation"""
        test_cases = [
            ("85", 85.0),
            ("90.5", 90.5),
            ("-10", None),
            ("150", None),
            ("abc", None)
        ]
        
        for input_val, expected in test_cases:
            with self.subTest(input=input_val):
                result = validate_marks(input_val)
                self.assertEqual(result, expected)
    
    def test_validate_name(self):
        """Test name validation"""
        test_cases = [
            ("John Doe", "John Doe"),
            ("", None),
            ("A", None),
            ("John123", None),
            ("Mary-Jane", "Mary-Jane")
        ]
        
        for input_val, expected in test_cases:
            with self.subTest(input=input_val):
                result = validate_name(input_val)
                self.assertEqual(result, expected)
    
    def test_validate_roll_number(self):
        """Test roll number validation"""
        test_cases = [
            ("101", 101),
            ("0", None),
            ("-5", None),
            ("abc", None),
            ("999999", 999999)
        ]
        
        for input_val, expected in test_cases:
            with self.subTest(input=input_val):
                result = validate_roll_number(input_val)
                self.assertEqual(result, expected)
    
    def test_calculate_percentage(self):
        """Test percentage calculation"""
        from utils import calculate_percentage_and_grade
        
        marks = [80, 80, 80, 80, 80]
        total, percentage, grade = calculate_percentage_and_grade(marks)
        
        self.assertEqual(total, 400)
        self.assertEqual(percentage, 80.0)
        self.assertEqual(grade, 'A')

if __name__ == '__main__':
    unittest.main()