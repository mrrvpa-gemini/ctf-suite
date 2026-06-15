"""ASCII Banner and header display"""

from .colors import Colors, get_color

class Banner:
    """Banner display manager"""
    
    MAIN_BANNER = r"""
    ╔═══════════════════════════════════════════════════════════════╗
    ║                   CTF SUITE PRO v5.0                         ║
    ║            Capture The Flag Framework                        ║
    ║                                                               ║
    ║         Advanced Security Analysis Toolkit                   ║
    ╚═══════════════════════════════════════════════════════════════╝
    """
    
    MODULES_BANNER = r"""
    ┌─────────────────────────────────────────────────────────────┐
    │                    AVAILABLE MODULES                        │
    └─────────────────────────────────────────────────────────────┘
    """
    
    MODULE_BANNERS = {
        'web': r"""
    ╔══════════════════════════════════════════════════════════════╗
    ║                    WEB ANALYSIS                              ║
    ╚══════════════════════════════════════════════════════════════╝
        """,
        'crypto': r"""
    ╔══════════════════════════════════════════════════════════════╗
    ║                    CRYPTO TOOLKIT                            ║
    ╚══════════════════════════════════════════════════════════════╝
        """,
        'forensic': r"""
    ╔══════════════════════════════════════════════════════════════╗
    ║                  DIGITAL FORENSICS                           ║
    ╚══════════════════════════════════════════════════════════════╝
        """,
        'stego': r"""
    ╔══════════════════════════════════════════════════════════════╗
    ║                  STEGANOGRAPHY                               ║
    ╚══════════════════════════════════════════════════════════════╝
        """,
        'reverse': r"""
    ╔══════════════════════════════════════════════════════════════╗
    ║                REVERSE ENGINEERING                           ║
    ╚══════════════════════════════════════════════════════════════╝
        """,
        'osint': r"""
    ╔══════════════════════════════════════════════════════════════╗
    ║                      OSINT                                   ║
    ╚══════════════════════════════════════════════════════════════╝
        """,
        'misc': r"""
    ╔══════════════════════════════════════════════════════════════╗
    ║                 MISC UTILITIES                               ║
    ╚══════════════════════════════════════════════════════════════╝
        """
    }
    
    @staticmethod
    def print_main(colored: bool = True):
        """Print main banner"""
        if colored:
            color = get_color('header')
            print(color + Banner.MAIN_BANNER + Colors.RESET)
        else:
            print(Banner.MAIN_BANNER)
    
    @staticmethod
    def print_module(module_name: str, colored: bool = True):
        """Print module-specific banner"""
        banner = Banner.MODULE_BANNERS.get(module_name, '')
        if colored:
            color = get_color('header')
            print(color + banner + Colors.RESET)
        else:
            print(banner)
    
    @staticmethod
    def print_modules(colored: bool = True):
        """Print modules banner"""
        if colored:
            color = get_color('header')
            print(color + Banner.MODULES_BANNER + Colors.RESET)
        else:
            print(Banner.MODULES_BANNER)
