"""
Menu display functions
Author: Your Name
Date: February 2025
"""

from utils import print_colored
from constants import APP_NAME

def show_header(title, char="=", width=50):
    """
    Display a formatted header
    Args:
        title: Header title
        char: Character to use for border
        width: Width of header
    """
    print_colored("\n" + char * width, "cyan")
    print_colored(title.center(width), "cyan")
    print_colored(char * width, "cyan")

def display_menu():
    """Display the main menu options with emojis and colors"""
    print_colored("\n" + "⭐" * 30, "yellow")
    print_colored(f"                    {APP_NAME}", "cyan")
    print_colored("⭐" * 30, "yellow")
    
    menu_options = [
        ("1️⃣  Add New Student", "Add a new student record with marks"),
        ("2️⃣  View All Students", "Display all student records"),
        ("3️⃣  Search Student", "Search by roll number, name, or grade"),
        ("4️⃣  Update Student Marks", "Modify existing student marks"),
        ("5️⃣  Delete Student Record", "Remove a student from the system"),
        ("6️⃣  Class Statistics", "View class averages and analytics"),
        ("7️⃣  Top Performers", "See the highest achieving students"),
        ("8️⃣  Grade Report", "Generate comprehensive grade reports"),
        ("9️⃣  Exit", "Save and exit the application")
    ]
    
    for option, description in menu_options:
        print_colored(f"\n{option}", "green")
        print_colored(f"   └─ {description}", "white")
    
    print_colored("\n" + "⭐" * 30, "yellow")

def display_help():
    """Display help information"""
    print_colored("\n📚 HELP & GUIDE", "cyan")
    print_colored("=" * 40, "white")
    print_colored("This system helps you manage student academic records.", "white")
    print_colored("\nFeatures:", "yellow")
    print_colored("• Add, view, update, and delete student records", "white")
    print_colored("• Automatic grade calculation based on percentages", "white")
    print_colored("• Search functionality with multiple criteria", "white")
    print_colored("• Class statistics and analytics", "white")
    print_colored("• Export reports to CSV/text files", "white")
    print_colored("• Data persistence with JSON file storage", "white")
    
    print_colored("\nGrade Scale:", "yellow")
    grades = [
        ("A+", "90-100%", "🌟"),
        ("A", "80-89%", "⭐"),
        ("B", "70-79%", "📘"),
        ("C", "60-69%", "📗"),
        ("D", "50-59%", "📙"),
        ("F", "Below 50%", "❌")
    ]
    
    for grade, range_str, emoji in grades:
        print_colored(f"  {emoji} Grade {grade}: {range_str}", "white")

def display_about():
    """Display about information"""
    print_colored("\nℹ️ ABOUT", "cyan")
    print_colored("=" * 40, "white")
    print_colored("Student Marks Management System", "green")
    print_colored("Version: 2.0.0", "white")
    print_colored("Developer: Your Name", "white")
    print_colored("Date: February 2025", "white")
    print_colored("\nTechnologies:", "yellow")
    print_colored("• Python 3.x", "white")
    print_colored("• JSON for data storage", "white")
    print_colored("• CSV for data export", "white")
    print_colored("• Object-Oriented Design", "white")
    print_colored("• Input Validation", "white")
    print_colored("\nGitHub: https://github.com/yourusername/student-marks-management", "cyan")

def display_statistics_summary(stats):
    """
    Display statistics summary
    Args:
        stats: Statistics dictionary from utils.calculate_statistics()
    """
    if not stats:
        return
    
    print_colored("\n📊 QUICK STATISTICS", "cyan")
    print_colored("-" * 30, "white")
    print_colored(f"Total Students: {stats['total_students']}", "white")
    print_colored(f"Pass Rate: {(stats['passed_count']/stats['total_students']*100):.1f}%", "green")
    print_colored(f"Class Average: {stats['avg_percentage']:.2f}%", "yellow")
    print_colored(f"Highest Score: {stats['max_percentage']:.2f}%", "green")
    print_colored(f"Lowest Score: {stats['min_percentage']:.2f}%", "red")