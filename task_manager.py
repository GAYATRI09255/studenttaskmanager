# Student Task Manager

tasks = []

def show_menu():
    print("\n--- Student Task Manager ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

def add_task():
    task = input("Enter task description: ")
    tasks.append({"task": task, "completed": False})
    print("Task added successfully.")

def view_tasks():
    if not tasks:
        print("No tasks available.")
        return
    for index, task in enumerate(tasks, start=1):
        status = "Done" if task["completed"] else "Pending"
        print(f"{index}. {task['task']} [{status}]")

def complete_task():
    view_tasks()
    try:
        task_no = int(input("Enter task number to mark as completed: "))
        tasks[task_no - 1]["completed"] = True
        print("Task marked as completed.")
    except:
        print("Invalid input.")

def delete_task():
    view_tasks()
    try:
        task_no = int(input("Enter task number to delete: "))
        tasks.pop(task_no - 1)
        print("Task deleted.")
    except:
        print("Invalid input.")

while True:
    show_menu()
    choice = input("Choose an option: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Exiting Task Manager. Goodbye!")
        break
    else:
        print("Please choose a valid option.")
