from todo import ToDoList
from task import Task


def main():
    todo_list = ToDoList()
    
    while True:
        print("\n To-Do List Menu:")
        print("1. Add Task")
        print("2. Show Tasks")
        print("3. Complete Task")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            todo_list.add_task(title, description)
        elif choice == '2':
            todo_list.show_tasks()
        elif choice == '3':
            index = int(input("Enter task index to mark as completed: ")) - 1
            todo_list.complete_task(index)
        elif choice == '4':
            print("Exiting the To-Do List application.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()