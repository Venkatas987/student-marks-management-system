#!/usr/bin/env python3
"""
Student Marks Management System
Main entry point for the application
Author: Your Name
Date: February 2025
"""

import sys
import os

# Add the current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from student_manager import StudentManager
from menu import display_menu, show_header
from utils import clear_screen, press_enter_to_continue, print_colored
from config import APP_NAME, APP_VERSION, APP_AUTHOR

def main():
    """Main function to run the Student Marks Management System"""
    manager = StudentManager()
    
    # Display welcome screen
    clear_screen()
    show_header(f"🎓 {APP_NAME} 🎓", "=", 60)
    print_colored(f"Version: {APP_VERSION}", "cyan")
    print_colored(f"Developer: {APP_AUTHOR}", "cyan")
    print_colored("Welcome to the Student Marks Management System!\n", "green")
    
    while True:
        try:
            display_menu()
            choice = input("\n🔹 Enter your choice (1-9): ").strip()
            
            # Menu options
            menu_options = {
                '1': manager.add_student,
                '2': manager.view_all_students,
                '3': manager.search_student,
                '4': manager.update_student,
                '5': manager.delete_student,
                '6': manager.calculate_class_average,
                '7': manager.view_top_performers,
                '8': manager.generate_grade_report,
                '9': exit_program
            }
            
            if choice in menu_options:
                clear_screen()
                menu_options[choice]()
                if choice != '9':
                    press_enter_to_continue()
            else:
                print_colored("❌ Invalid choice! Please enter a number between 1 and 9.", "red")
                press_enter_to_continue()
                
        except KeyboardInterrupt:
            print_colored("\n\n👋 Program interrupted. Goodbye!", "yellow")
            sys.exit(0)
        except Exception as e:
            print_colored(f"❌ An unexpected error occurred: {e}", "red")
            press_enter_to_continue()

def exit_program():
    """Exit the program gracefully"""
    print_colored("\n👋 Thank you for using Student Marks Management System!", "green")
    print_colored("Goodbye! Have a great day! 🌟", "yellow")
    sys.exit(0)

if __name__ == "__main__":
    main()