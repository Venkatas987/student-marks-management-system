"""
File handling operations for data persistence
Author: Your Name
Date: February 2025
"""

import json
import os
import shutil
from datetime import datetime
from utils import print_colored

class FileHandler:
    """Handle file operations for student data"""
    
    def __init__(self, filename="students_data.json"):
        """
        Initialize file handler
        Args:
            filename: Name of the data file
        """
        self.filename = filename
        self.backup_dir = "backups"
        self._ensure_directories()
    
    def _ensure_directories(self):
        """Ensure required directories exist"""
        directories = [self.backup_dir]
        for directory in directories:
            if not os.path.exists(directory):
                os.makedirs(directory)
    
    def save_data(self, data):
        """
        Save data to JSON file
        Args:
            data: Dictionary data to save
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Convert data to JSON serializable format
            serializable_data = {}
            for roll_no, student in data.items():
                serializable_data[str(roll_no)] = student
            
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(serializable_data, f, indent=4, ensure_ascii=False)
            
            # Create backup
            self._create_backup()
            
            return True
            
        except Exception as e:
            print_colored(f"❌ Error saving data: {e}", "red")
            return False
    
    def load_data(self):
        """
        Load data from JSON file
        Returns:
            dict: Loaded data or None if error
        """
        if not os.path.exists(self.filename):
            return None
        
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                serializable_data = json.load(f)
            
            # Convert string keys back to integers
            data = {}
            for roll_no, student in serializable_data.items():
                data[int(roll_no)] = student
            
            return data
            
        except Exception as e:
            print_colored(f"❌ Error loading data: {e}", "red")
            return None
    
    def _create_backup(self):
        """Create a backup of the data file"""
        if not os.path.exists(self.filename):
            return
        
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_filename = f"backup_{timestamp}.json"
            backup_path = os.path.join(self.backup_dir, backup_filename)
            
            shutil.copy2(self.filename, backup_path)
            
            # Clean old backups (keep last 5)
            self._clean_old_backups(keep=5)
            
        except Exception as e:
            print_colored(f"⚠️ Warning: Could not create backup: {e}", "yellow")
    
    def _clean_old_backups(self, keep=5):
        """
        Clean old backup files
        Args:
            keep: Number of latest backups to keep
        """
        try:
            backups = [f for f in os.listdir(self.backup_dir) 
                      if f.startswith("backup_") and f.endswith(".json")]
            
            if len(backups) <= keep:
                return
            
            # Sort by creation time
            backups.sort(reverse=True)
            
            # Delete older backups
            for backup in backups[keep:]:
                os.remove(os.path.join(self.backup_dir, backup))
                
        except Exception as e:
            print_colored(f"⚠️ Warning: Could not clean backups: {e}", "yellow")
    
    def restore_from_backup(self, backup_filename=None):
        """
        Restore data from a backup file
        Args:
            backup_filename: Specific backup to restore (None for latest)
        Returns:
            dict: Restored data or None if error
        """
        if backup_filename:
            backup_path = os.path.join(self.backup_dir, backup_filename)
        else:
            # Get latest backup
            backups = [f for f in os.listdir(self.backup_dir) 
                      if f.startswith("backup_") and f.endswith(".json")]
            
            if not backups:
                print_colored("❌ No backups found!", "red")
                return None
            
            backups.sort(reverse=True)
            backup_path = os.path.join(self.backup_dir, backups[0])
        
        try:
            with open(backup_path, 'r', encoding='utf-8') as f:
                serializable_data = json.load(f)
            
            # Convert string keys back to integers
            data = {}
            for roll_no, student in serializable_data.items():
                data[int(roll_no)] = student
            
            print_colored(f"✅ Restored from backup: {backup_path}", "green")
            return data
            
        except Exception as e:
            print_colored(f"❌ Error restoring backup: {e}", "red")
            return None
    
    def export_to_json(self, data, filename=None):
        """
        Export data to a specific JSON file
        Args:
            data: Data to export
            filename: Output filename
        Returns:
            bool: True if successful
        """
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"export_{timestamp}.json"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            
            print_colored(f"✅ Data exported to {filename}", "green")
            return True
            
        except Exception as e:
            print_colored(f"❌ Error exporting data: {e}", "red")
            return False