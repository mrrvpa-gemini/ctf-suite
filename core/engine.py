"""Main CTF Suite Engine"""

import sys
from .menu import MenuSystem
from .ui import UIManager
from .config import global_config
from .utils import Utils

class CTFEngine:
    """Main execution engine for CTF Suite"""
    
    def __init__(self):
        self.ui = UIManager(theme=global_config.get('theme', 'dark'))
        self.menu = MenuSystem(self.ui)
        self.running = True
    
    def run(self):
        """Main execution loop"""
        try:
            while self.running:
                choice = self.menu.show_main_menu()
                self._handle_main_choice(choice)
        except KeyboardInterrupt:
            self.ui.print_info("Exiting...")
            sys.exit(0)
    
    def _handle_main_choice(self, choice: str):
        """Handle main menu choice"""
        if choice == '01':
            self._handle_web_module()
        elif choice == '02':
            self._handle_crypto_module()
        elif choice == '03':
            self._handle_forensic_module()
        elif choice == '04':
            self._handle_stego_module()
        elif choice == '05':
            self._handle_reverse_module()
        elif choice == '06':
            self._handle_osint_module()
        elif choice == '07':
            self._handle_misc_module()
        elif choice == '08':
            self._handle_plugin_manager()
        elif choice == '09':
            self._handle_settings()
        elif choice == '00':
            self.running = False
        else:
            self.ui.print_error("Invalid choice")
    
    def _handle_web_module(self):
        """Handle web analysis module"""
        while True:
            choice = self.menu.show_web_menu()
            if choice == '0':
                break
            self.ui.print_info(f"Web module - Option {choice} (Coming soon...)")
    
    def _handle_crypto_module(self):
        """Handle crypto module"""
        while True:
            choice = self.menu.show_crypto_menu()
            if choice == '0':
                break
            self.ui.print_info(f"Crypto module - Option {choice} (Coming soon...)")
    
    def _handle_forensic_module(self):
        """Handle forensic module"""
        while True:
            choice = self.menu.show_forensic_menu()
            if choice == '0':
                break
            self.ui.print_info(f"Forensic module - Option {choice} (Coming soon...)")
    
    def _handle_stego_module(self):
        """Handle steganography module"""
        while True:
            choice = self.menu.show_stego_menu()
            if choice == '0':
                break
            self.ui.print_info(f"Stego module - Option {choice} (Coming soon...)")
    
    def _handle_reverse_module(self):
        """Handle reverse engineering module"""
        while True:
            choice = self.menu.show_reverse_menu()
            if choice == '0':
                break
            self.ui.print_info(f"Reverse module - Option {choice} (Coming soon...)")
    
    def _handle_osint_module(self):
        """Handle OSINT module"""
        while True:
            choice = self.menu.show_osint_menu()
            if choice == '0':
                break
            self.ui.print_info(f"OSINT module - Option {choice} (Coming soon...)")
    
    def _handle_misc_module(self):
        """Handle misc utilities module"""
        while True:
            choice = self.menu.show_misc_menu()
            if choice == '0':
                break
            self.ui.print_info(f"Misc module - Option {choice} (Coming soon...)")
    
    def _handle_plugin_manager(self):
        """Handle plugin manager"""
        self.ui.print_info("Plugin Manager (Coming soon...)")
    
    def _handle_settings(self):
        """Handle settings"""
        self.ui.print_info("Settings (Coming soon...)")
