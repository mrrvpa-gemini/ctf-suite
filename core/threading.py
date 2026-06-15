"""Threading utilities for concurrent operations"""

import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Callable, List, Any

class ThreadManager:
    """Manages threading operations"""
    
    def __init__(self, max_workers: int = 10):
        self.max_workers = max_workers
    
    def execute_parallel(self, func: Callable, items: List[Any], *args, **kwargs) -> List[Any]:
        """Execute function in parallel on items"""
        results = []
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {executor.submit(func, item, *args, **kwargs): item for item in items}
            
            for future in as_completed(futures):
                try:
                    result = future.result()
                    results.append(result)
                except Exception as e:
                    results.append(None)
        
        return results
    
    def execute_batch(self, func: Callable, args_list: List[tuple]) -> List[Any]:
        """Execute function with different arguments in parallel"""
        results = []
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {executor.submit(func, *args): args for args in args_list}
            
            for future in as_completed(futures):
                try:
                    result = future.result()
                    results.append(result)
                except Exception as e:
                    results.append(None)
        
        return results
