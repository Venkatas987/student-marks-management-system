"""
Unit tests for validation functions
Author: Your Name
Date: February 2025
"""

import unittest
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from validation import (
    validate_email,
    validate_contact,
    validate_menu_choice,
    validate_percentage
)

class TestValidation(unittest.TestCase):
    """Test cases for validation functions"""
    
    def test_validate_email(self):
        """Test email validation"""
        test_cases = [
            ("test@example.com", "test@example.com"),
            ("invalid.email", None),
            ("test@.com", None),
            ("", None),
            ("user.name@domain.co.uk", "user.name@domain.co.uk")
        ]
        
        for input_val, expected in test_cases:
            with self.subTest(input=input_val):
                result = validate_email(input_val)
                self.assertEqual(result, expected)
    
    def test_validate_contact(self):
        """Test contact number validation"""
        test_cases = [
            ("1234567890", "1234567890"),
            ("+1-234-567-8900", "12345678900"),
            ("123", None),
            ("abcdefghij", None),
            ("1234567890123456", None)
        ]
        
        for input_val, expected in test_cases:
            with self.subTest(input=input_val):
                result = validate_contact(input_val)
                self.assertEqual(result, expected)
    
    def test_validate_menu_choice(self):
        """Test menu choice validation"""
        test_cases = [
            ("5", 5),
            ("10", None),
            ("0", None),
            ("abc", None),
            ("3", 3)
        ]
        
        for input_val, expected in test_cases:
            with self.subTest(input=input_val):
                result = validate_menu_choice(input_val, 1, 9)
                self.assertEqual(result, expected)
    
    def test_validate_percentage(self):
        """Test percentage validation"""
        test_cases = [
            (85.5, True),
            (101, False),
            (-5, False),
            (0, True),
            (100, True)
        ]
        
        for input_val, expected in test_cases:
            with self.subTest(input=input_val):
                result = validate_percentage(input_val)
                self.assertEqual(result, expected)

if __name__ == '__main__':
    unittest.main()