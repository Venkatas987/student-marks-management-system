"""
Configuration settings for the application
Author: Your Name
Date: February 2025
"""

import os
from constants import APP_NAME, APP_VERSION, APP_AUTHOR

class Config:
    """Configuration class for application settings"""
    
    # Application settings
    APP_NAME = APP_NAME
    APP_VERSION = APP_VERSION
    APP_AUTHOR = APP_AUTHOR
    
    # File settings
    DATA_FILE = "students_data.json"
    BACKUP_DIR = "backups"
    EXPORT_DIR = "exports"
    
    # Display settings
    TABLE_WIDTH = 80
    USE_COLORS = True
    USE_EMOJIS = True
    
    # Performance settings
    AUTO_SAVE = True
    AUTO_BACKUP = True
    BACKUP_COUNT = 5
    
    # Validation settings
    STRICT_VALIDATION = True
    ALLOW_HALF_MARKS = True
    
    @classmethod
    def create_directories(cls):
        """Create necessary directories"""
        directories = [cls.BACKUP_DIR, cls.EXPORT_DIR]
        
        for directory in directories:
            if not os.path.exists(directory):
                os.makedirs(directory)
    
    @classmethod
    def get_settings(cls):
        """Get all settings as dictionary"""
        return {
            key: value for key, value in cls.__dict__.items() 
            if not key.startswith('_') and not callable(value)
        }

# Development configuration
DEV_CONFIG = {
    'DEBUG': True,
    'TESTING': True,
    'LOG_LEVEL': 'DEBUG'
}

# Production configuration
PROD_CONFIG = {
    'DEBUG': False,
    'TESTING': False,
    'LOG_LEVEL': 'WARNING'
}

# Current environment (change to PROD_CONFIG for deployment)
CURRENT_CONFIG = DEV_CONFIG