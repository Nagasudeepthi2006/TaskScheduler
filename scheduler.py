import heapq
from task import Task

class TaskScheduler:
    def __init__(self):
        self.tasks = {}
        self.priority_queue = []
    
    def add_task(self, task_id, name, priority, deadline=None, duration=1):
        task = Task(task_id, name, priority, deadline, duration)
        self.tasks[task_id] = task
        heapq.heappush(self.priority_queue, task)
    
    def get_next_task(self):
        while self.priority_queue:
            task = heapq.heappop(self.priority_queue)
            if task.status == "pending":
                heapq.heappush(self.priority_queue, task)
                return task
        return None
    
    def complete_task(self, task_id):
        if task_id in self.tasks:
            self.tasks[task_id].complete()
            return True
        return False
    
    def get_all_tasks(self):
        return list(self.tasks.values())
    
    def get_tasks_by_priority(self):
        return sorted(self.tasks.values(), key=lambda t: t.priority, reverse=True)
    
    def get_tasks_by_deadline(self):
        tasks_with_deadline = [t for t in self.tasks.values() if t.deadline]
        return sorted(tasks_with_deadline, key=lambda t: t.deadline)
    
    def get_tasks_by_priority_level(self, min_priority):
        return [t for t in self.tasks.values() if t.priority >= min_priority]
    
    def get_pending_tasks(self):
        return [t for t in self.tasks.values() if t.status == "pending"]
    
    def get_completed_tasks(self):
        return [t for t in self.tasks.values() if t.status == "completed"]
    
    def remove_task(self, task_id):
        if task_id in self.tasks:
            del self.tasks[task_id]
            self.priority_queue = [t for t in self.priority_queue if t.task_id != task_id]
            heapq.heapify(self.priority_queue)
            return True
        return False
    
    def get_statistics(self):
        total = len(self.tasks)
        pending = len(self.get_pending_tasks())
        completed = len(self.get_completed_tasks())
        
        avg_priority = sum(t.priority for t in self.tasks.values()) / total if total > 0 else 0
        
        return {
            'total': total,
            'pending': pending,
            'completed': completed,
            'avg_priority': round(avg_priority, 2)
        }
