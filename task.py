from datetime import datetime

class Task:
    def __init__(self, task_id, name, priority, deadline=None, duration=1):
        self.task_id = task_id
        self.name = name
        self.priority = priority
        self.deadline = deadline
        self.duration = duration
        self.status = "pending"
        self.created_at = datetime.now()
    
    def complete(self):
        self.status = "completed"
    
    def __repr__(self):
        return f"Task({self.task_id}, '{self.name}', priority={self.priority}, status={self.status})"
    
    def __lt__(self, other):
        return self.priority > other.priority
