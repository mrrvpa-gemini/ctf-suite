"""Command-line argument parser"""

import argparse

class ArgumentParser:
    """Custom argument parser for CTF Suite"""
    
    def __init__(self):
        self.parser = argparse.ArgumentParser(
            description='CTF Suite PRO v5.0 - Capture The Flag Framework',
            formatter_class=argparse.RawDescriptionHelpFormatter
        )
        self._setup_arguments()
    
    def _setup_arguments(self):
        """Setup command-line arguments"""
        # Module selection
        self.parser.add_argument(
            '-m', '--module',
            choices=['web', 'crypto', 'forensic', 'stego', 'reverse', 'osint', 'misc'],
            help='Select module to use'
        )
        
        # Action
        self.parser.add_argument(
            '-a', '--action',
            help='Action to perform'
        )
        
        # Input
        self.parser.add_argument(
            '-i', '--input',
            help='Input data or file'
        )
        
        # Output format
        self.parser.add_argument(
            '-f', '--format',
            choices=['json', 'csv', 'table', 'xml'],
            default='table',
            help='Output format'
        )
        
        # Output file
        self.parser.add_argument(
            '-o', '--output',
            help='Output file'
        )
        
        # Verbose
        self.parser.add_argument(
            '-v', '--verbose',
            action='store_true',
            help='Verbose output'
        )
        
        # Debug
        self.parser.add_argument(
            '-d', '--debug',
            action='store_true',
            help='Debug mode'
        )
    
    def parse_args(self):
        """Parse command-line arguments"""
        return self.parser.parse_args()
