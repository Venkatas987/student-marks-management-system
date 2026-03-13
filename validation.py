"""
Input validation functions
Author: Your Name
Date: February 2025
"""

import re
from constants import SUBJECTS

def validate_roll_number(roll_input):
    """
    Validate and return roll number
    Args:
        roll_input: String input from user
    Returns:
        int: Validated roll number or None if invalid
    """
    try:
        roll_no = int(roll_input.strip())
        if roll_no <= 0:
            print("❌ Roll number must be positive!")
            return None
        if roll_no > 999999:
            print("❌ Roll number too large!")
            return None
        return roll_no
    except ValueError:
        print("❌ Invalid input! Please enter a valid integer.")
        return None

def validate_name(name_input):
    """
    Validate and return student name
    Args:
        name_input: String input from user
    Returns:
        str: Validated name or None if invalid
    """
    name = name_input.strip()
    
    if not name:
        print("❌ Name cannot be empty!")
        return None
    
    if len(name) < 2:
        print("❌ Name must be at least 2 characters long!")
        return None
    
    if len(name) > 50:
        print("❌ Name must be less than 50 characters!")
        return None
    
    # Allow letters, spaces, dots, and hyphens
    if not all(c.isalpha() or c.isspace() or c in ".-" for c in name):
        print("❌ Name should contain only letters, spaces, dots, and hyphens!")
        return None
    
    return name.title()

def validate_email(email_input):
    """
    Validate email address
    Args:
        email_input: String input from user
    Returns:
        str: Validated email or None if invalid
    """
    email = email_input.strip()
    
    if not email:
        return None  # Email is optional
    
    # Simple email validation pattern
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    if not re.match(pattern, email):
        print("❌ Invalid email format!")
        return None
    
    return email.lower()

def validate_contact(contact_input):
    """
    Validate contact number
    Args:
        contact_input: String input from user
    Returns:
        str: Validated contact or None if invalid
    """
    contact = contact_input.strip()
    
    if not contact:
        return None  # Contact is optional
    
    # Remove any non-digit characters
    contact = re.sub(r'\D', '', contact)
    
    if len(contact) < 10:
        print("❌ Contact number must be at least 10 digits!")
        return None
    
    if len(contact) > 15:
        print("❌ Contact number too long!")
        return None
    
    return contact

def validate_marks(mark_input):
    """
    Validate and return marks
    Args:
        mark_input: String input from user
    Returns:
        float: Validated marks or None if invalid
    """
    try:
        mark = float(mark_input)
        
        if mark < 0:
            print("❌ Marks cannot be negative!")
            return None
        
        if mark > 100:
            print("❌ Marks cannot exceed 100!")
            return None
        
        # Allow half marks? (like 85.5)
        if mark * 2 != int(mark * 2):
            print("❌ Marks can have at most one decimal place!")
            return None
        
        return mark
        
    except ValueError:
        print("❌ Invalid input! Please enter a number.")
        return None

def validate_subject_marks(subjects):
    """
    Get valid marks for all subjects with enhanced validation
    Args:
        subjects: List of subject names
    Returns:
        list: List of validated marks
    """
    marks = []
    
    for i, subject in enumerate(subjects, 1):
        while True:
            print(f"  {i}. {subject}: ", end="")
            mark_input = input()
            
            mark = validate_marks(mark_input)
            
            if mark is not None:
                marks.append(mark)
                break
            
            print("     Please enter a valid mark between 0 and 100.")
    
    return marks

def validate_percentage(percentage):
    """
    Validate percentage value
    Args:
        percentage: Percentage value to validate
    Returns:
        bool: True if valid, False otherwise
    """
    return 0 <= percentage <= 100

def validate_grade(grade):
    """
    Validate grade
    Args:
        grade: Grade to validate
    Returns:
        bool: True if valid, False otherwise
    """
    valid_grades = ['A+', 'A', 'B', 'C', 'D', 'F']
    return grade in valid_grades

def validate_menu_choice(choice, min_val=1, max_val=9):
    """
    Validate menu choice
    Args:
        choice: User input
        min_val: Minimum allowed value
        max_val: Maximum allowed value
    Returns:
        int: Validated choice or None if invalid
    """
    try:
        choice_int = int(choice)
        
        if min_val <= choice_int <= max_val:
            return choice_int
        else:
            print(f"❌ Choice must be between {min_val} and {max_val}!")
            return None
            
    except ValueError:
        print("❌ Invalid input! Please enter a number.")
        return None