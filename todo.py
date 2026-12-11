import os
FILE_NAME="tasks.txt"
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME,"r") as file:
            return [task.strip() for task in file.readlines()]
    return []
def save_tasks(tasks):
    with open(FILE_NAME,"w") as file:
        for task in tasks:
            file.write(task + "\n")
def view_tasks(tasks):
    print("\n===== YOUR TO-DO LIST =====")
    if not tasks:
        print("No tasks available.")
    else:
        for index,task in enumerate(tasks,start=1):
            print(f"{index}. {task}")
def add_task(tasks):
    task=input("Enter a new task: ").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks)
        print("Task added successfully!")
    else:
        print("Task cannot be empty.")
def remove_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        choice=int(input("Enter task number to remove: "))
        if 1 <= choice <= len(tasks):
            removed=tasks.pop(choice - 1)
            save_tasks(tasks)
            print(f"'{removed}' removed successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")
def main():
    tasks=load_tasks()
    while True:
        print("\n===== TO-DO LIST APPLICATION =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Exit")
        choice=input("Enter your choice: ")
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("Thank you for using To-Do List Application!")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()
