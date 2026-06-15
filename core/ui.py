"""User Interface Manager"""

from .colors import get_color, Colors
from .banner import Banner
from .utils import Utils
from typing import List, Dict

class UIManager:
    """Manages terminal UI and display"""
    
    def __init__(self, theme: str = 'dark'):
        self.theme = theme
    
    def print_menu(self, title: str, options: Dict[str, str]):
        """Print formatted menu"""
        color = get_color('menu', self.theme)
        title_color = get_color('title', self.theme)
        
        print(f"\n{title_color}{title}{Colors.RESET}\n")
        
        for key, value in options.items():
            print(f"{color}[{key}]{Colors.RESET} {value}")
    
    def print_header(self, text: str):
        """Print colored header"""
        color = get_color('header', self.theme)
        print(f"\n{color}{text}{Colors.RESET}")
    
    def print_success(self, text: str):
        """Print success message"""
        color = get_color('success', self.theme)
        print(f"\n{color}✓ {text}{Colors.RESET}")
    
    def print_error(self, text: str):
        """Print error message"""
        color = get_color('error', self.theme)
        print(f"\n{color}✗ {text}{Colors.RESET}")
    
    def print_warning(self, text: str):
        """Print warning message"""
        color = get_color('warning', self.theme)
        print(f"\n{color}⚠ {text}{Colors.RESET}")
    
    def print_info(self, text: str):
        """Print info message"""
        color = get_color('info', self.theme)
        print(f"\n{color}ℹ {text}{Colors.RESET}")
    
    def get_input(self, prompt: str = "> "):
        """Get user input with colored prompt"""
        color = get_color('input', self.theme)
        try:
            return input(f"{color}{prompt}{Colors.RESET}")
        except KeyboardInterrupt:
            return None
    
    def get_choice(self, prompt: str = "Enter choice"):
        """Get user choice from menu"""
        while True:
            choice = self.get_input(f"{prompt} > ")
            if choice is not None:
                return choice
