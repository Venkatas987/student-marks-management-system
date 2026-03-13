"""
Student Manager Class - Handles all student operations
Author: Your Name
Date: February 2025
"""

from validation import (
    validate_roll_number,
    validate_name,
    validate_marks,
    validate_subject_marks
)
from utils import (
    calculate_grade,
    calculate_percentage_and_grade,
    format_student_table,
    format_detailed_student,
    print_colored,
    export_to_csv,
    import_from_csv
)
from constants import SUBJECTS, GRADE_BOUNDARIES, GRADE_EMOJIS
from file_handler import FileHandler
from datetime import datetime

class StudentManager:
    """Main class to manage student records"""
    
    def __init__(self):
        """Initialize empty students dictionary"""
        self.students = {}
        self.subjects = SUBJECTS
        self.file_handler = FileHandler("students_data.json")
        self.load_data()
    
    def load_data(self):
        """Load existing data from file"""
        saved_data = self.file_handler.load_data()
        if saved_data:
            self.students = saved_data
            print_colored(f"✅ Loaded {len(self.students)} student records from file.", "green")
    
    def save_data(self):
        """Save data to file"""
        self.file_handler.save_data(self.students)
    
    def add_student(self):
        """Add a new student record"""
        print_colored("\n" + "📝 ADD NEW STUDENT".center(50, "-"), "cyan")
        
        # Get and validate roll number
        while True:
            roll_no = validate_roll_number(input("Enter Roll Number: "))
            if roll_no is None:
                continue
            if roll_no in self.students:
                print_colored("❌ Roll number already exists! Please enter a unique roll number.", "red")
                continue
            break
        
        # Get student name
        name = validate_name(input("Enter Student Name: "))
        if name is None:
            return
        
        # Get student email (optional)
        email = input("Enter Student Email (optional): ").strip()
        
        # Get student contact (optional)
        contact = input("Enter Student Contact (optional): ").strip()
        
        # Get marks for subjects
        print_colored("\n📚 Enter marks for 5 subjects (out of 100):", "yellow")
        marks = validate_subject_marks(self.subjects)
        
        # Calculate total, percentage, and grade
        total, percentage, grade = calculate_percentage_and_grade(marks)
        
        # Create student record with additional fields
        self.students[roll_no] = {
            'name': name,
            'email': email if email else None,
            'contact': contact if contact else None,
            'marks': marks,
            'total': total,
            'percentage': round(percentage, 2),
            'grade': grade,
            'registration_date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'status': 'Active'
        }
        
        # Save to file
        self.save_data()
        
        print_colored(f"\n✅ Student {name} added successfully!", "green")
        self._display_student_summary(roll_no)
    
    def view_all_students(self):
        """Display all student records"""
        if not self.students:
            print_colored("\n📝 No students found in the system!", "yellow")
            return
        
        print_colored("\n" + "📊 ALL STUDENT RECORDS".center(70, "="), "cyan")
        
        # Calculate statistics
        total_students = len(self.students)
        avg_percentage = sum(s['percentage'] for s in self.students.values()) / total_students
        passed_students = sum(1 for s in self.students.values() if s['grade'] != 'F')
        
        print_colored(f"\n📈 Statistics: Total: {total_students} | Average: {avg_percentage:.2f}% | Passed: {passed_students}/{total_students}", "yellow")
        print(format_student_table(self.students))
    
    def search_student(self):
        """Search for a student by roll number or name"""
        if not self.students:
            print_colored("\n📝 No students found in the system!", "yellow")
            return
        
        print_colored("\n" + "🔍 SEARCH STUDENT".center(50, "-"), "cyan")
        print("1. Search by Roll Number")
        print("2. Search by Name")
        print("3. Search by Grade")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            self._search_by_roll()
        elif choice == '2':
            self._search_by_name()
        elif choice == '3':
            self._search_by_grade()
        else:
            print_colored("❌ Invalid choice!", "red")
    
    def _search_by_roll(self):
        """Search student by roll number"""
        roll_no = validate_roll_number(input("Enter Roll Number to search: "))
        if roll_no is None:
            return
        
        if roll_no in self.students:
            self._display_detailed_student(roll_no)
        else:
            print_colored(f"❌ Student with Roll Number {roll_no} not found!", "red")
    
    def _search_by_name(self):
        """Search students by name (partial match)"""
        search_name = input("Enter student name to search: ").strip().lower()
        
        found_students = {
            roll: data for roll, data in self.students.items() 
            if search_name in data['name'].lower()
        }
        
        if found_students:
            print_colored(f"\n✅ Found {len(found_students)} student(s):", "green")
            for roll, data in found_students.items():
                print_colored(f"  • {roll}: {data['name']} - Grade: {data['grade']}", "white")
        else:
            print_colored("❌ No students found with that name!", "red")
    
    def _search_by_grade(self):
        """Search students by grade"""
        grade = input("Enter grade to search (A+, A, B, C, D, F): ").upper().strip()
        
        if grade not in GRADE_BOUNDARIES:
            print_colored("❌ Invalid grade!", "red")
            return
        
        found_students = {
            roll: data for roll, data in self.students.items() 
            if data['grade'] == grade
        }
        
        if found_students:
            emoji = GRADE_EMOJIS.get(grade, "📚")
            print_colored(f"\n{emoji} Students with Grade {grade}:", "green")
            for roll, data in found_students.items():
                print_colored(f"  • {roll}: {data['name']} - {data['percentage']}%", "white")
        else:
            print_colored(f"❌ No students found with grade {grade}!", "red")
    
    def update_student(self):
        """Update an existing student's marks"""
        if not self.students:
            print_colored("\n📝 No students found in the system!", "yellow")
            return
        
        print_colored("\n" + "✏️ UPDATE STUDENT MARKS".center(50, "-"), "cyan")
        
        roll_no = validate_roll_number(input("Enter Roll Number to update: "))
        if roll_no is None:
            return
        
        if roll_no in self.students:
            student = self.students[roll_no]
            print_colored(f"\nCurrent details for {student['name']}:", "yellow")
            print_colored(f"Current Marks: {student['marks']}", "white")
            print_colored(f"Current Grade: {student['grade']}", "white")
            
            print_colored("\n📚 Enter new marks for 5 subjects (out of 100):", "yellow")
            new_marks = validate_subject_marks(self.subjects)
            
            # Recalculate total, percentage, and grade
            total, percentage, grade = calculate_percentage_and_grade(new_marks)
            
            # Update student record
            student['marks'] = new_marks
            student['total'] = total
            student['percentage'] = round(percentage, 2)
            student['grade'] = grade
            student['last_updated'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # Save to file
            self.save_data()
            
            print_colored(f"\n✅ Student {student['name']}'s marks updated successfully!", "green")
            self._display_student_summary(roll_no)
        else:
            print_colored(f"❌ Student with Roll Number {roll_no} not found!", "red")
    
    def delete_student(self):
        """Delete a student record"""
        if not self.students:
            print_colored("\n📝 No students found in the system!", "yellow")
            return
        
        print_colored("\n" + "🗑️ DELETE STUDENT RECORD".center(50, "-"), "cyan")
        
        roll_no = validate_roll_number(input("Enter Roll Number to delete: "))
        if roll_no is None:
            return
        
        if roll_no in self.students:
            student = self.students[roll_no]
            print_colored(f"\nStudent to delete: {student['name']} (Grade: {student['grade']})", "yellow")
            confirm = input("Are you sure you want to delete this record? (y/n): ").lower()
            
            if confirm == 'y':
                del self.students[roll_no]
                self.save_data()
                print_colored(f"✅ Student {student['name']} deleted successfully!", "green")
            else:
                print_colored("Deletion cancelled.", "yellow")
        else:
            print_colored(f"❌ Student with Roll Number {roll_no} not found!", "red")
    
    def calculate_class_average(self):
        """Calculate and display class averages"""
        if not self.students:
            print_colored("\n📝 No students found in the system!", "yellow")
            return
        
        print_colored("\n" + "📈 CLASS STATISTICS".center(50, "="), "cyan")
        
        # Basic statistics
        percentages = [data['percentage'] for data in self.students.values()]
        avg_percentage = sum(percentages) / len(percentages)
        max_percentage = max(percentages)
        min_percentage = min(percentages)
        
        # Calculate subject-wise averages
        subject_averages = []
        subject_max = []
        subject_min = []
        
        for i in range(5):
            subject_marks = [data['marks'][i] for data in self.students.values()]
            subject_averages.append(sum(subject_marks) / len(subject_marks))
            subject_max.append(max(subject_marks))
            subject_min.append(min(subject_marks))
        
        # Grade distribution
        grade_distribution = {grade: 0 for grade in GRADE_BOUNDARIES}
        for data in self.students.values():
            grade_distribution[data['grade']] += 1
        
        # Display statistics
        print_colored(f"\n📊 Overall Statistics:", "yellow")
        print_colored(f"  • Total Students: {len(self.students)}", "white")
        print_colored(f"  • Average Percentage: {avg_percentage:.2f}%", "white")
        print_colored(f"  • Highest Percentage: {max_percentage:.2f}%", "green")
        print_colored(f"  • Lowest Percentage: {min_percentage:.2f}%", "red")
        print_colored(f"  • Class Average Grade: {calculate_grade(avg_percentage)}", "white")
        
        print_colored(f"\n📚 Subject-wise Analysis:", "yellow")
        for i, subject in enumerate(self.subjects):
            print_colored(f"  • {subject}:", "cyan")
            print_colored(f"      Average: {subject_averages[i]:.2f}", "white")
            print_colored(f"      Highest: {subject_max[i]}", "green")
            print_colored(f"      Lowest: {subject_min[i]}", "red")
    
    def view_top_performers(self):
        """Display top performing students"""
        if not self.students:
            print_colored("\n📝 No students found in the system!", "yellow")
            return
        
        print_colored("\n" + "🏆 TOP PERFORMERS".center(50, "="), "cyan")
        
        # Sort students by percentage
        sorted_students = sorted(
            self.students.items(), 
            key=lambda x: x[1]['percentage'], 
            reverse=True
        )
        
        print_colored(f"\n{'Rank':<6} {'Roll No':<10} {'Name':<20} {'Percentage':<12} {'Grade':<6}", "yellow")
        print_colored("-" * 60, "white")
        
        for rank, (roll_no, data) in enumerate(sorted_students[:5], 1):
            medal = "🥇" if rank == 1 else "🥈" if rank == 2 else "🥉" if rank == 3 else "  "
            grade_emoji = GRADE_EMOJIS.get(data['grade'], "📚")
            
            if rank == 1:
                print_colored(f"{medal} {rank:<3} {roll_no:<10} {data['name']:<20} {data['percentage']:<12} {grade_emoji} {data['grade']}", "green")
            elif rank == 2:
                print_colored(f"{medal} {rank:<3} {roll_no:<10} {data['name']:<20} {data['percentage']:<12} {grade_emoji} {data['grade']}", "cyan")
            elif rank == 3:
                print_colored(f"{medal} {rank:<3} {roll_no:<10} {data['name']:<20} {data['percentage']:<12} {grade_emoji} {data['grade']}", "yellow")
            else:
                print_colored(f"{medal} {rank:<3} {roll_no:<10} {data['name']:<20} {data['percentage']:<12} {grade_emoji} {data['grade']}", "white")
    
    def generate_grade_report(self):
        """Generate a comprehensive grade report"""
        if not self.students:
            print_colored("\n📝 No students found in the system!", "yellow")
            return
        
        print_colored("\n" + "📋 COMPREHENSIVE GRADE REPORT".center(70, "="), "cyan")
        
        # Grade distribution with emojis
        grade_distribution = {grade: 0 for grade in GRADE_BOUNDARIES}
        for data in self.students.values():
            grade_distribution[data['grade']] += 1
        
        print_colored("\n📊 Grade Distribution:", "yellow")
        print_colored("-" * 50, "white")
        
        for grade in ['A+', 'A', 'B', 'C', 'D', 'F']:
            if grade_distribution[grade] > 0:
                count = grade_distribution[grade]
                percentage = (count / len(self.students)) * 100
                bar = "█" * int(percentage / 2)  # Scale for better visualization
                emoji = GRADE_EMOJIS.get(grade, "📚")
                
                print_colored(f"  {emoji} Grade {grade}: {count:2} students ({percentage:5.1f}%) {bar}", "white")
        
        # Pass/Fail statistics
        passed = sum(1 for data in self.students.values() if data['grade'] != 'F')
        failed = len(self.students) - passed
        
        print_colored(f"\n📈 Pass/Fail Statistics:", "yellow")
        print_colored(f"  ✅ Passed: {passed} students ({(passed/len(self.students)*100):.1f}%)", "green")
        print_colored(f"  ❌ Failed: {failed} students ({(failed/len(self.students)*100):.1f}%)", "red" if failed > 0 else "white")
        
        # Export option
        choice = input("\n📁 Export report to file? (y/n): ").lower()
        if choice == 'y':
            self._export_grade_report()
    
    def _export_grade_report(self):
        """Export grade report to a text file"""
        filename = f"grade_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        
        with open(filename, 'w') as f:
            f.write("STUDENT MARKS MANAGEMENT SYSTEM - GRADE REPORT\n")
            f.write("=" * 50 + "\n")
            f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total Students: {len(self.students)}\n\n")
            
            f.write("STUDENT DETAILS:\n")
            f.write("-" * 70 + "\n")
            for roll, data in self.students.items():
                f.write(f"Roll No: {roll}\n")
                f.write(f"Name: {data['name']}\n")
                f.write(f"Marks: {data['marks']}\n")
                f.write(f"Total: {data['total']}/500\n")
                f.write(f"Percentage: {data['percentage']}%\n")
                f.write(f"Grade: {data['grade']}\n")
                f.write("-" * 30 + "\n")
        
        print_colored(f"✅ Report exported to {filename}", "green")
    
    def _display_detailed_student(self, roll_no):
        """Display detailed information for a specific student"""
        print_colored(format_detailed_student(roll_no, self.students[roll_no], self.subjects), "white")
    
    def _display_student_summary(self, roll_no):
        """Display summary for a student"""
        data = self.students[roll_no]
        grade_emoji = GRADE_EMOJIS.get(data['grade'], "📚")
        print_colored(f"  • Total Marks: {data['total']}/500", "white")
        print_colored(f"  • Percentage: {data['percentage']:.2f}%", "white")
        print_colored(f"  • Grade: {grade_emoji} {data['grade']}", "white")