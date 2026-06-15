"""Menu System for CTF Suite"""

from .ui import UIManager
from .banner import Banner
from .colors import Colors

class MenuSystem:
    """Main menu system"""
    
    def __init__(self, ui_manager: UIManager):
        self.ui = ui_manager
    
    def show_main_menu(self):
        """Display main menu"""
        Banner.print_main()
        
        options = {
            '01': 'Web Analysis',
            '02': 'Crypto Toolkit',
            '03': 'Digital Forensics',
            '04': 'Steganography',
            '05': 'Reverse Engineering',
            '06': 'OSINT',
            '07': 'Misc Utilities',
            '08': 'Plugin Manager',
            '09': 'Settings',
            '00': 'Exit'
        }
        
        self.ui.print_menu('Main Menu', options)
        return self.ui.get_choice()
    
    def show_web_menu(self):
        """Display web analysis menu"""
        Banner.print_module('web')
        
        options = {
            '1': 'Crawl Website',
            '2': 'Header Analysis',
            '3': 'Cookie Inspector',
            '4': 'Form Extractor',
            '5': 'Technology Detection',
            '6': 'WAF Detection',
            '7': 'Endpoint Scanner',
            '8': 'Parameter Discovery',
            '9': 'Redirect Chain Analysis',
            '0': 'Back to Main Menu'
        }
        
        self.ui.print_menu('Web Analysis', options)
        return self.ui.get_choice()
    
    def show_crypto_menu(self):
        """Display crypto menu"""
        Banner.print_module('crypto')
        
        options = {
            '1': 'Hash Identification',
            '2': 'Caesar Cipher',
            '3': 'Vigenère Cipher',
            '4': 'ROT Cipher',
            '5': 'XOR Cipher',
            '6': 'Base Encoding/Decoding',
            '7': 'Frequency Analysis',
            '8': 'Entropy Calculator',
            '0': 'Back to Main Menu'
        }
        
        self.ui.print_menu('Crypto Toolkit', options)
        return self.ui.get_choice()
    
    def show_forensic_menu(self):
        """Display forensic menu"""
        Banner.print_module('forensic')
        
        options = {
            '1': 'File Type Detection',
            '2': 'Metadata Extraction',
            '3': 'String Extraction',
            '4': 'Hex Viewer',
            '5': 'File Carving',
            '6': 'Archive Analysis',
            '7': 'Signature Verification',
            '0': 'Back to Main Menu'
        }
        
        self.ui.print_menu('Digital Forensics', options)
        return self.ui.get_choice()
    
    def show_stego_menu(self):
        """Display steganography menu"""
        Banner.print_module('stego')
        
        options = {
            '1': 'Image Analysis',
            '2': 'EXIF Extraction',
            '3': 'LSB Detection',
            '4': 'PNG Chunk Analysis',
            '5': 'Audio Steganography',
            '6': 'Spectrogram Analysis',
            '0': 'Back to Main Menu'
        }
        
        self.ui.print_menu('Steganography', options)
        return self.ui.get_choice()
    
    def show_reverse_menu(self):
        """Display reverse engineering menu"""
        Banner.print_module('reverse')
        
        options = {
            '1': 'ELF Analysis',
            '2': 'PE Analysis',
            '3': 'APK Analysis',
            '4': 'Import/Export Analysis',
            '5': 'Symbol Analysis',
            '6': 'Entropy Detection',
            '7': 'Packer Detection',
            '0': 'Back to Main Menu'
        }
        
        self.ui.print_menu('Reverse Engineering', options)
        return self.ui.get_choice()
    
    def show_osint_menu(self):
        """Display OSINT menu"""
        Banner.print_module('osint')
        
        options = {
            '1': 'DNS Lookup',
            '2': 'WHOIS Query',
            '3': 'IP Information',
            '4': 'Certificate Search',
            '5': 'Subdomain Enumeration',
            '6': 'ASN Lookup',
            '7': 'Geolocation',
            '0': 'Back to Main Menu'
        }
        
        self.ui.print_menu('OSINT', options)
        return self.ui.get_choice()
    
    def show_misc_menu(self):
        """Display misc utilities menu"""
        Banner.print_module('misc')
        
        options = {
            '1': 'JWT Decoder',
            '2': 'QR Code',
            '3': 'Barcode Analysis',
            '4': 'Unicode Analysis',
            '5': 'Timestamp Converter',
            '6': 'Regex Tester',
            '7': 'JSON Parser',
            '8': 'XML Parser',
            '0': 'Back to Main Menu'
        }
        
        self.ui.print_menu('Misc Utilities', options)
        return self.ui.get_choice()
