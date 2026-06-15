"""Session Management"""

import json
import os
from datetime import datetime
from typing import Dict, Any

class Session:
    """Session management for CTF Suite"""
    
    def __init__(self, session_id: str, session_dir: str = './sessions'):
        self.session_id = session_id
        self.session_dir = session_dir
        self.session_file = os.path.join(session_dir, f"{session_id}.json")
        self.data = {}
        os.makedirs(session_dir, exist_ok=True)
        self.load()
    
    def load(self):
        """Load session from file"""
        if os.path.exists(self.session_file):
            try:
                with open(self.session_file, 'r') as f:
                    self.data = json.load(f)
            except:
                self.data = {'created_at': datetime.now().isoformat()}
        else:
            self.data = {'created_at': datetime.now().isoformat()}
    
    def save(self):
        """Save session to file"""
        self.data['updated_at'] = datetime.now().isoformat()
        try:
            with open(self.session_file, 'w') as f:
                json.dump(self.data, f, indent=4)
        except:
            pass
    
    def set(self, key: str, value: Any):
        """Set session value"""
        self.data[key] = value
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get session value"""
        return self.data.get(key, default)
    
    def delete(self, key: str):
        """Delete session value"""
        if key in self.data:
            del self.data[key]
