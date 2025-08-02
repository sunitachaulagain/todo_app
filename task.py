class Task:
    def __init__(self, title,description):
        self.title = title
        self.description = description
        self.completed = False

    def mark_completed(self):
        self.completed = True
        
    def __str__(self): 
        status = "completed" if self.completed else "Not Completed"
        return f"Task: {self.title}\n Description: {self.description}\n status: {status}\n "    
    
