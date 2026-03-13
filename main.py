from scheduler import TaskScheduler
from datetime import datetime, timedelta

def main():
    print("Task Scheduler")
    print()
    
    scheduler = TaskScheduler()
    
    print("Adding tasks...")
    deadline1 = datetime.now() + timedelta(days=2)
    deadline2 = datetime.now() + timedelta(days=1)
    deadline3 = datetime.now() + timedelta(days=3)
    
    scheduler.add_task(1, "Complete project report", priority=5, deadline=deadline1, duration=3)
    scheduler.add_task(2, "Review code", priority=3, deadline=deadline2, duration=1)
    scheduler.add_task(3, "Team meeting", priority=4, deadline=deadline1, duration=2)
    scheduler.add_task(4, "Fix critical bug", priority=5, deadline=deadline2, duration=2)
    scheduler.add_task(5, "Write documentation", priority=2, deadline=deadline3, duration=1)
    print("Tasks added")
    print()
    
    print("All tasks:")
    tasks = scheduler.get_all_tasks()
    for task in tasks:
        print(f"  {task.task_id}. {task.name} (Priority: {task.priority}, Status: {task.status})")
    print()
    
    print("Getting next task by priority...")
    next_task = scheduler.get_next_task()
    if next_task:
        print(f"  Next task: {next_task.name} (Priority: {next_task.priority})")
    print()
    
    print("Tasks sorted by priority:")
    priority_tasks = scheduler.get_tasks_by_priority()
    for task in priority_tasks:
        print(f"  {task.name} - Priority {task.priority}")
    print()
    
    print("Tasks sorted by deadline:")
    deadline_tasks = scheduler.get_tasks_by_deadline()
    for task in deadline_tasks:
        deadline_str = task.deadline.strftime("%Y-%m-%d") if task.deadline else "No deadline"
        print(f"  {task.name} - Deadline: {deadline_str}")
    print()
    
    print("High priority tasks (priority >= 4):")
    high_priority = scheduler.get_tasks_by_priority_level(4)
    for task in high_priority:
        print(f"  {task.name} - Priority {task.priority}")
    print()
    
    print("Completing task 2...")
    scheduler.complete_task(2)
    print()
    
    print("Pending tasks:")
    pending = scheduler.get_pending_tasks()
    for task in pending:
        print(f"  {task.name} - {task.status}")
    print()
    
    print("Completed tasks:")
    completed = scheduler.get_completed_tasks()
    for task in completed:
        print(f"  {task.name} - {task.status}")
    print()
    
    print("Task statistics:")
    stats = scheduler.get_statistics()
    print(f"  Total tasks: {stats['total']}")
    print(f"  Pending: {stats['pending']}")
    print(f"  Completed: {stats['completed']}")
    print(f"  Average priority: {stats['avg_priority']}")

if __name__ == "__main__":
    main()
