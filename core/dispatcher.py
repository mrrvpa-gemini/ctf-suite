"""Task Dispatcher"""

class Dispatcher:
    """Handles task dispatching and routing"""
    
    def __init__(self):
        self.handlers = {}
    
    def register_handler(self, name: str, handler):
        """Register a task handler"""
        self.handlers[name] = handler
    
    def dispatch(self, task_name: str, *args, **kwargs):
        """Dispatch a task"""
        if task_name in self.handlers:
            return self.handlers[task_name](*args, **kwargs)
        else:
            raise ValueError(f"Unknown task: {task_name}")
    
    def list_handlers(self):
        """List all registered handlers"""
        return list(self.handlers.keys())
