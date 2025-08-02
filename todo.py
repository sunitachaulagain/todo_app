class ToDoList:
    def __init__(self):
        self.tasks = []  # List to store tasks (each as a dictionary)
        
    
    #this method add task to the todo list    
    def add_task(self,title,description):
        task = {
            "title": title,
            "description": description,
            "completed": False
        }
        self.tasks.append(task)
        print(f"Task '{title}' added successfully.")
        
    #this method show tasks in the todo list    
    def show_tasks(self):
        if not self.tasks:
            print("No tasks available.")
        for i, task in enumerate(self.tasks):
            status = "completed" if task["completed"] else "Not Done"
            print(f"{i + 1}. {task['title']} - {task['description']} - {status}")
            
    #this method mark task as completed in the todo list
    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["completed"] = True
            print(f"Task '{self.tasks[index]['title']}' marked as completed.")
        else:
            print("Invalid task index.")        