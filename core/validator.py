"""Input validation utilities"""

import re
from typing import Any

class Validator:
    """Input validation helper"""
    
    @staticmethod
    def is_valid_url(url: str) -> bool:
        """Validate URL"""
        url_pattern = re.compile(
            r'^https?://',
            re.IGNORECASE
        )
        return bool(url_pattern.match(url))
    
    @staticmethod
    def is_valid_ip(ip: str) -> bool:
        """Validate IP address"""
        ip_pattern = re.compile(
            r'^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$'
        )
        return bool(ip_pattern.match(ip))
    
    @staticmethod
    def is_valid_domain(domain: str) -> bool:
        """Validate domain name"""
        domain_pattern = re.compile(
            r'^(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)*[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$',
            re.IGNORECASE
        )
        return bool(domain_pattern.match(domain))
    
    @staticmethod
    def is_valid_email(email: str) -> bool:
        """Validate email address"""
        email_pattern = re.compile(
            r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        )
        return bool(email_pattern.match(email))
    
    @staticmethod
    def is_valid_hash(hash_value: str, hash_type: str = 'md5') -> bool:
        """Validate hash format"""
        hash_patterns = {
            'md5': r'^[a-fA-F0-9]{32}$',
            'sha1': r'^[a-fA-F0-9]{40}$',
            'sha256': r'^[a-fA-F0-9]{64}$',
            'sha512': r'^[a-fA-F0-9]{128}$'
        }
        
        pattern = hash_patterns.get(hash_type, '')
        if not pattern:
            return False
        
        return bool(re.match(pattern, hash_value))
