"""Color management and terminal styling"""

from colorama import Fore, Back, Style, init

init(autoreset=True)

class Colors:
    """Terminal color constants"""
    
    # Foreground colors
    RED = Fore.RED
    GREEN = Fore.GREEN
    YELLOW = Fore.YELLOW
    BLUE = Fore.BLUE
    MAGENTA = Fore.MAGENTA
    CYAN = Fore.CYAN
    WHITE = Fore.WHITE
    BLACK = Fore.BLACK
    
    # Background colors
    BG_RED = Back.RED
    BG_GREEN = Back.GREEN
    BG_YELLOW = Back.YELLOW
    BG_BLUE = Back.BLUE
    BG_MAGENTA = Back.MAGENTA
    BG_CYAN = Back.CYAN
    BG_WHITE = Back.WHITE
    BG_BLACK = Back.BLACK
    
    # Styles
    BRIGHT = Style.BRIGHT
    DIM = Style.DIM
    NORMAL = Style.NORMAL
    RESET = Style.RESET_ALL

class ColorScheme:
    """Color schemes for different themes"""
    
    DARK_THEME = {
        'header': Colors.CYAN + Colors.BRIGHT,
        'title': Colors.MAGENTA + Colors.BRIGHT,
        'menu': Colors.GREEN,
        'input': Colors.YELLOW,
        'success': Colors.GREEN,
        'error': Colors.RED,
        'warning': Colors.YELLOW,
        'info': Colors.CYAN,
        'reset': Colors.RESET
    }
    
    LIGHT_THEME = {
        'header': Colors.BLUE,
        'title': Colors.MAGENTA,
        'menu': Colors.GREEN,
        'input': Colors.BLACK,
        'success': Colors.GREEN,
        'error': Colors.RED,
        'warning': Colors.YELLOW,
        'info': Colors.BLUE,
        'reset': Colors.RESET
    }
    
    NEON_THEME = {
        'header': Colors.CYAN + Colors.BRIGHT,
        'title': Colors.MAGENTA + Colors.BRIGHT,
        'menu': Colors.GREEN + Colors.BRIGHT,
        'input': Colors.YELLOW + Colors.BRIGHT,
        'success': Colors.GREEN + Colors.BRIGHT,
        'error': Colors.RED + Colors.BRIGHT,
        'warning': Colors.YELLOW + Colors.BRIGHT,
        'info': Colors.CYAN + Colors.BRIGHT,
        'reset': Colors.RESET
    }

def get_color(color_name: str, theme: str = 'dark') -> str:
    """Get color from current theme"""
    themes = {
        'dark': ColorScheme.DARK_THEME,
        'light': ColorScheme.LIGHT_THEME,
        'neon': ColorScheme.NEON_THEME
    }
    return themes.get(theme, ColorScheme.DARK_THEME).get(color_name, '')
