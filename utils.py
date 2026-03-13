"""
Utility functions for calculations, formatting, and display
Author: Your Name
Date: February 2025
"""

import os
import platform
import json
import csv
from datetime import datetime
from constants import GRADE_BOUNDARIES, GRADE_EMOJIS, COLOR_CODES

# Color printing function for cross-platform support
def print_colored(text, color='white'):
    """
    Print colored text to console
    Args:
        text: Text to print
        color: Color name (red, green, yellow, blue, magenta, cyan, white)
    """
    if color in COLOR_CODES:
        print(f"{COLOR_CODES[color]}{text}{COLOR_CODES['reset']}")
    else:
        print(text)

def clear_screen():
    """Clear the terminal screen"""
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')

def press_enter_to_continue():
    """Wait for user to press Enter"""
    input("\n⏎ Press Enter to continue...")

def calculate_grade(percentage):
    """
    Calculate grade based on percentage
    Args:
        percentage: Student's percentage
    Returns:
        str: Grade (A+, A, B, C, D, F)
    """
    for grade, (min_score, max_score) in GRADE_BOUNDARIES.items():
        if min_score <= percentage <= max_score:
            return grade
    return 'F'

def calculate_percentage_and_grade(marks):
    """
    Calculate percentage and grade from marks
    Args:
        marks: List of marks for 5 subjects
    Returns:
        tuple: (total_marks, percentage, grade)
    """
    total_marks = sum(marks)
    percentage = (total_marks / 500) * 100
    grade = calculate_grade(percentage)
    return total_marks, percentage, grade

def format_student_table(students):
    """
    Format student records as a table
    Args:
        students: Dictionary of student records
    Returns:
        str: Formatted table
    """
    if not students:
        return "No students found."
    
    # Table headers
    table = f"\n{'Roll No':<10} {'Name':<20} {'Total':<10} {'Percentage':<12} {'Grade':<6}\n"
    table += "-" * 62 + "\n"
    
    # Table rows
    for roll_no, data in students.items():
        grade_emoji = GRADE_EMOJIS.get(data['grade'], "")
        table += f"{roll_no:<10} {data['name']:<20} {data['total']:<10} {data['percentage']:<12} {grade_emoji} {data['grade']:<6}\n"
    
    return table

def format_detailed_student(roll_no, data, subjects):
    """
    Format detailed student information
    Args:
        roll_no: Student roll number
        data: Student data dictionary
        subjects: List of subjects
    Returns:
        str: Formatted student details
    """
    output = "\n" + "=" * 60 + "\n"
    output += f"📋 STUDENT DETAILS (Roll No: {roll_no})\n"
    output += "=" * 60 + "\n"
    output += f"👤 Name: {data['name']}\n"
    
    if data.get('email'):
        output += f"📧 Email: {data['email']}\n"
    
    if data.get('contact'):
        output += f"📞 Contact: {data['contact']}\n"
    
    output += f"📅 Registered: {data.get('registration_date', 'N/A')}\n"
    output += f"📊 Total Marks: {data['total']}/500\n"
    output += f"📈 Percentage: {data['percentage']:.2f}%\n"
    output += f"🏷️ Grade: {GRADE_EMOJIS.get(data['grade'], '')} {data['grade']}\n"
    output += f"📝 Status: {data.get('status', 'Active')}\n"
    
    # Subject-wise marks with pass/fail indicators
    output += "\n📖 Subject-wise Performance:\n"
    output += "-" * 40 + "\n"
    
    for i, (subject, mark) in enumerate(zip(subjects, data['marks'])):
        status = "✅ PASS" if mark >= 40 else "❌ FAIL"
        color = "🟢" if mark >= 40 else "🔴"
        emoji = "🌟" if mark >= 90 else "📘" if mark >= 75 else "📗" if mark >= 60 else "📕"
        output += f"  {color} {emoji} {subject:15}: {mark:3} - {status}\n"
    
    output += "=" * 60 + "\n"
    
    return output

def export_to_csv(students, filename=None):
    """
    Export student data to CSV file
    Args:
        students: Dictionary of student records
        filename: Output filename (optional)
    Returns:
        str: Filename of exported CSV
    """
    if not filename:
        filename = f"students_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['roll_no', 'name', 'email', 'contact', 'marks_math', 
                     'marks_physics', 'marks_chemistry', 'marks_english', 
                     'marks_cs', 'total', 'percentage', 'grade', 'registration_date']
        
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        
        for roll_no, data in students.items():
            row = {
                'roll_no': roll_no,
                'name': data['name'],
                'email': data.get('email', ''),
                'contact': data.get('contact', ''),
                'marks_math': data['marks'][0],
                'marks_physics': data['marks'][1],
                'marks_chemistry': data['marks'][2],
                'marks_english': data['marks'][3],
                'marks_cs': data['marks'][4],
                'total': data['total'],
                'percentage': data['percentage'],
                'grade': data['grade'],
                'registration_date': data.get('registration_date', '')
            }
            writer.writerow(row)
    
    return filename

def import_from_csv(filename):
    """
    Import student data from CSV file
    Args:
        filename: CSV file to import
    Returns:
        dict: Imported student records
    """
    students = {}
    
    try:
        with open(filename, 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            
            for row in reader:
                marks = [
                    float(row['marks_math']),
                    float(row['marks_physics']),
                    float(row['marks_chemistry']),
                    float(row['marks_english']),
                    float(row['marks_cs'])
                ]
                
                students[int(row['roll_no'])] = {
                    'name': row['name'],
                    'email': row['email'] if row['email'] else None,
                    'contact': row['contact'] if row['contact'] else None,
                    'marks': marks,
                    'total': float(row['total']),
                    'percentage': float(row['percentage']),
                    'grade': row['grade'],
                    'registration_date': row['registration_date']
                }
        
        return students
        
    except Exception as e:
        print_colored(f"❌ Error importing CSV: {e}", "red")
        return None

def calculate_statistics(students):
    """
    Calculate various statistics from student data
    Args:
        students: Dictionary of student records
    Returns:
        dict: Statistics dictionary
    """
    if not students:
        return None
    
    percentages = [s['percentage'] for s in students.values()]
    total_marks_list = [s['total'] for s in students.values()]
    
    stats = {
        'total_students': len(students),
        'avg_percentage': sum(percentages) / len(percentages),
        'max_percentage': max(percentages),
        'min_percentage': min(percentages),
        'avg_total': sum(total_marks_list) / len(total_marks_list),
        'max_total': max(total_marks_list),
        'min_total': min(total_marks_list),
        'passed_count': sum(1 for s in students.values() if s['grade'] != 'F'),
        'failed_count': sum(1 for s in students.values() if s['grade'] == 'F')
    }
    
    # Grade distribution
    stats['grade_distribution'] = {}
    for grade in GRADE_BOUNDARIES:
        stats['grade_distribution'][grade] = sum(1 for s in students.values() if s['grade'] == grade)
    
    return stats

def validate_file_path(filepath, extension=None):
    """
    Validate file path
    Args:
        filepath: Path to validate
        extension: Required file extension (optional)
    Returns:
        bool: True if valid, False otherwise
    """
    if not filepath:
        return False
    
    if extension:
        if not filepath.lower().endswith(extension.lower()):
            print_colored(f"❌ File must have {extension} extension!", "red")
            return False
    
    # Check if directory exists
    directory = os.path.dirname(filepath)
    if directory and not os.path.exists(directory):
        print_colored(f"❌ Directory {directory} does not exist!", "red")
        return False
    
    return True