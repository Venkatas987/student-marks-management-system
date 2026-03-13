"""
Constants used throughout the application
Author: Your Name
Date: February 2025
"""

# Application information
APP_NAME = "STUDENT MARKS MANAGEMENT SYSTEM"
APP_VERSION = "2.0.0"
APP_AUTHOR = "Your Name"

# Subject names
SUBJECTS = ["Mathematics", "Physics", "Chemistry", "English", "Computer Science"]

# Grade boundaries
GRADE_BOUNDARIES = {
    'A+': (90, 100),
    'A': (80, 89.99),
    'B': (70, 79.99),
    'C': (60, 69.99),
    'D': (50, 59.99),
    'F': (0, 49.99)
}

# Grade emojis for visual representation
GRADE_EMOJIS = {
    'A+': '🌟',
    'A': '⭐',
    'B': '📘',
    'C': '📗',
    'D': '📙',
    'F': '❌'
}

# Color codes for terminal output
COLOR_CODES = {
    'red': '\033[91m',
    'green': '\033[92m',
    'yellow': '\033[93m',
    'blue': '\033[94m',
    'magenta': '\033[95m',
    'cyan': '\033[96m',
    'white': '\033[97m',
    'reset': '\033[0m'
}

# File paths
DATA_DIR = "data"
STUDENTS_FILE = "students_data.json"
BACKUP_DIR = "backups"

# Menu options
MENU_OPTIONS = {
    1: "Add New Student",
    2: "View All Students",
    3: "Search Student",
    4: "Update Student Marks",
    5: "Delete Student Record",
    6: "Calculate Class Average",
    7: "View Top Performers",
    8: "Generate Grade Report",
    9: "Exit"
}

# Validation constants
MAX_NAME_LENGTH = 50
MIN_NAME_LENGTH = 2
MAX_ROLL_NUMBER = 999999
MAX_MARKS = 100
MIN_MARKS = 0
PASSING_MARKS = 40

# Subject codes for CSV export
SUBJECT_CODES = {
    "Mathematics": "MATH",
    "Physics": "PHY",
    "Chemistry": "CHEM",
    "English": "ENG",
    "Computer Science": "CS"
}

# Database schema (for future expansion)
DB_SCHEMA = {
    "students": {
        "roll_no": "INTEGER PRIMARY KEY",
        "name": "TEXT NOT NULL",
        "email": "TEXT",
        "contact": "TEXT",
        "math_marks": "REAL",
        "physics_marks": "REAL",
        "chemistry_marks": "REAL",
        "english_marks": "REAL",
        "cs_marks": "REAL",
        "total": "REAL",
        "percentage": "REAL",
        "grade": "TEXT",
        "registration_date": "TEXT",
        "status": "TEXT"
    }
}