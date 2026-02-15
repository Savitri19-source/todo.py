import os

def load_tasks(filename):
    """Loads tasks from a file into a list."""
    tasks = []
    if os.path.exists(filename):
        with open(filename, "r") as file:
            for line in file:
                tasks.append(line.strip())
    return tasks

def save_tasks(filename, tasks):
    """Saves the list of tasks to a file."""
    with open(filename, "w") as file:
        for task in tasks:
            file.write(task + "\n")

def view_tasks(tasks):
    """Displays the list of tasks."""
    print("\n--- To-Do List ---")
    if not tasks:
        print("Your list is empty.")
    else:
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")
    print("------------------\n")

def add_task(tasks):
    """Adds a new task to the list."""
    task = input("Enter the task you want to add: ")
    tasks.append(task)
    print(f"Task '{task}' added successfully.")

def remove_task(tasks):
    """Removes a task from the list."""
    view_tasks(tasks)
    if tasks:
        try:
            task_num = int(input("Enter the number of the task to remove: "))
            if 1 <= task_num <= len(tasks):
                removed = tasks.pop(task_num - 1)
                print(f"Task '{removed}' removed successfully.")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

def main():
    filename = "todo_list_data.txt"  # Using a separate file to avoid conflict
    tasks = load_tasks(filename)

    while True:
        print("\nOptions:")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")
        
        choice = input("Choose an option (1-4): ")

        if choice == '1':
            view_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
            save_tasks(filename, tasks) # Save after add
        elif choice == '3':
            remove_task(tasks)
            save_tasks(filename, tasks) # Save after remove
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
