"""Output formatter for various formats"""

import json
import csv
from typing import List, Dict, Any
from io import StringIO

class Formatter:
    """Output formatter"""
    
    @staticmethod
    def to_json(data: Any, indent: int = 2) -> str:
        """Format data as JSON"""
        return json.dumps(data, indent=indent)
    
    @staticmethod
    def to_csv(data: List[Dict], fieldnames: List[str] = None) -> str:
        """Format data as CSV"""
        if not data:
            return ""
        
        if fieldnames is None:
            fieldnames = list(data[0].keys())
        
        output = StringIO()
        writer = csv.DictWriter(output, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
        return output.getvalue()
    
    @staticmethod
    def to_table(data: List[Dict], headers: List[str] = None) -> str:
        """Format data as table"""
        from tabulate import tabulate
        
        if not data:
            return ""
        
        if headers is None:
            headers = "keys"
        
        return tabulate(data, headers=headers, tablefmt="grid")
    
    @staticmethod
    def to_dict_list(data: List[Dict]) -> List[Dict]:
        """Keep data as dictionary list"""
        return data
