"""Task Scheduler"""
from collections import defaultdict

class TaskScheduler:
    def __init__(self):
        self.queue = []
        self.completed = []
    
    def add(self, task):
        self.queue.append(task)
    
    def next(self):
        if self.queue:
            return self.queue.pop(0)
        return None
    
    def mark_complete(self, task_id):
        for t in self.queue:
            if t.id == task_id:
                t.status = "completed"
                self.completed.append(t)
                self.queue.remove(t)
                break
