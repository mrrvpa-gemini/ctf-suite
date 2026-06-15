"""Configuration management for CTF Suite"""

import os
import json
from pathlib import Path
from typing import Any, Dict

class Config:
    """Configuration handler for CTF Suite"""
    
    DEFAULT_CONFIG = {
        'theme': 'dark',
        'output_format': 'pretty',
        'cache_enabled': True,
        'max_threads': 10,
        'timeout': 30,
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'proxy': None,
        'verbose': False,
        'debug': False,
        'log_level': 'INFO',
        'session_dir': './sessions',
        'cache_dir': './cache',
        'database_dir': './database',
        'wordlist_dir': './wordlists'
    }
    
    def __init__(self, config_file: str = 'config.json'):
        self.config_file = config_file
        self.config = self.DEFAULT_CONFIG.copy()
        self.load()
    
    def load(self):
        """Load configuration from file"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    user_config = json.load(f)
                    self.config.update(user_config)
            except Exception as e:
                print(f"Error loading config: {e}")
                self.config = self.DEFAULT_CONFIG.copy()
    
    def save(self):
        """Save configuration to file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=4)
        except Exception as e:
            print(f"Error saving config: {e}")
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value"""
        return self.config.get(key, default)
    
    def set(self, key: str, value: Any):
        """Set configuration value"""
        self.config[key] = value
    
    def get_all(self) -> Dict[str, Any]:
        """Get all configuration"""
        return self.config.copy()
    
    def reset(self):
        """Reset to default configuration"""
        self.config = self.DEFAULT_CONFIG.copy()
        self.save()

# Global config instance
global_config = Config()
