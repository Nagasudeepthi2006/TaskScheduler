# Task Scheduler

Priority-based task scheduling system with deadline management.

## Features
- Add tasks with priority and deadline
- Get next task by priority (using heap)
- Sort tasks by priority or deadline
- Mark tasks as completed
- Filter by priority level
- Get pending and completed tasks
- Task statistics
- Priority queue implementation

## Project Structure
```
TaskScheduler/
├── task.py          # Task data structure
├── scheduler.py     # Task scheduler with priority queue
├── main.py         # Example usage
├── requirements.txt
└── README.md
```

## Usage

Run the example:
```bash
python main.py
```

Use in your code:
```python
from scheduler import TaskScheduler
from datetime import datetime, timedelta

# Create scheduler
scheduler = TaskScheduler()

# Add tasks
deadline = datetime.now() + timedelta(days=2)
scheduler.add_task(1, "Complete report", priority=5, deadline=deadline, duration=3)
scheduler.add_task(2, "Review code", priority=3, duration=1)

# Get next task by priority
next_task = scheduler.get_next_task()

# Get all tasks sorted by priority
tasks = scheduler.get_tasks_by_priority()

# Get tasks sorted by deadline
tasks = scheduler.get_tasks_by_deadline()

# Get high priority tasks
high_priority = scheduler.get_tasks_by_priority_level(4)

# Complete task
scheduler.complete_task(1)

# Get pending tasks
pending = scheduler.get_pending_tasks()

# Get completed tasks
completed = scheduler.get_completed_tasks()

# Get statistics
stats = scheduler.get_statistics()
```

## Task Properties
- task_id: Unique identifier
- name: Task description
- priority: Integer (higher = more important)
- deadline: Optional datetime
- duration: Estimated time in hours
- status: "pending" or "completed"
- created_at: Creation timestamp

## Features Explained

### Priority Queue
Uses Python heapq for O(log n) insertion and O(1) peek

### Sorting
- By priority: Highest priority first
- By deadline: Earliest deadline first

### Filtering
- By priority level: Tasks >= specified priority
- By status: Pending or completed

### Statistics
- Total task count
- Pending/completed counts
- Average priority

## Time Complexity
- Add task: O(log n)
- Get next task: O(log n)
- Get all tasks: O(n)
- Sort by priority: O(n log n)
- Sort by deadline: O(n log n)
- Complete task: O(n)
- Filter: O(n)

## Space Complexity
- O(n) where n is number of tasks
