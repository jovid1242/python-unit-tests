from datetime import datetime

class Task:
    def __init__(self, title, description=""):
        self.id = id(self)  
        self.title = title
        self.description = description
        self.completed = False
        self.created_at = datetime.now()
    
    def toggle(self):
        self.completed = not self.completed

class TodoList:
    def __init__(self):
        self.tasks = {}
    
    def add(self, title, description=""):
        task = Task(title, description)
        self.tasks[task.id] = task
        return task
    
    def get(self, task_id):
        return self.tasks.get(task_id)
    
    def get_all(self):
        return list(self.tasks.values())
    
    def update(self, task_id, title=None, description=None):
        task = self.get(task_id)
        if not task:
            return False
        if title:
            task.title = title
        if description is not None:
            task.description = description
        return True
    
    def delete(self, task_id):
        return bool(self.tasks.pop(task_id, None))
    
    def complete(self, task_id):
        task = self.get(task_id)
        if task:
            task.completed = True
            return True
        return False
    
    def uncomplete(self, task_id):
        task = self.get(task_id)
        if task:
            task.completed = False
            return True
        return False
    
    def get_completed(self):
        return [t for t in self.tasks.values() if t.completed]
    
    def get_pending(self):
        return [t for t in self.tasks.values() if not t.completed]