"""Utility functions for CTF Suite"""

import os
import sys
import hashlib
from typing import Any, List, Dict
from pathlib import Path

class Utils:
    """Common utility functions"""
    
    @staticmethod
    def clear_screen():
        """Clear terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def print_section(title: str, char: str = '=', width: int = 60):
        """Print formatted section title"""
        print(f"\n{char * width}")
        print(f"{title.center(width)}")
        print(f"{char * width}\n")
    
    @staticmethod
    def print_success(message: str):
        """Print success message"""
        print(f"\n✓ {message}")
    
    @staticmethod
    def print_error(message: str):
        """Print error message"""
        print(f"\n✗ {message}")
    
    @staticmethod
    def print_warning(message: str):
        """Print warning message"""
        print(f"\n⚠ {message}")
    
    @staticmethod
    def print_info(message: str):
        """Print info message"""
        print(f"\nℹ {message}")
    
    @staticmethod
    def get_file_hash(filepath: str, algorithm: str = 'md5') -> str:
        """Calculate file hash"""
        hash_obj = hashlib.new(algorithm)
        with open(filepath, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b''):
                hash_obj.update(chunk)
        return hash_obj.hexdigest()
    
    @staticmethod
    def create_directories(paths: List[str]):
        """Create multiple directories"""
        for path in paths:
            Path(path).mkdir(parents=True, exist_ok=True)
    
    @staticmethod
    def ensure_dir_exists(directory: str):
        """Ensure directory exists, create if not"""
        Path(directory).mkdir(parents=True, exist_ok=True)
    
    @staticmethod
    def file_exists(filepath: str) -> bool:
        """Check if file exists"""
        return os.path.isfile(filepath)
    
    @staticmethod
    def dir_exists(directory: str) -> bool:
        """Check if directory exists"""
        return os.path.isdir(directory)
    
    @staticmethod
    def get_files_in_dir(directory: str, extension: str = None) -> List[str]:
        """Get all files in directory"""
        if not os.path.isdir(directory):
            return []
        
        files = []
        for file in os.listdir(directory):
            filepath = os.path.join(directory, file)
            if os.path.isfile(filepath):
                if extension is None or file.endswith(extension):
                    files.append(filepath)
        return files
    
    @staticmethod
    def size_to_human_readable(size_bytes: int) -> str:
        """Convert bytes to human readable format"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} PB"
    
    @staticmethod
    def pause():
        """Pause and wait for user input"""
        input("\nPress Enter to continue...")
