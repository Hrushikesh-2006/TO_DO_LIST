
def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            return [line.strip() for line in file]
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")


def add_task(tasks):
    task = input("Enter your task: ")

    if task.strip() == "":
        print("Task cannot be empty!")
        return

    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("No tasks available!")
    else:
        print("\n===== YOUR TO-DO LIST =====")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")


def remove_task(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        task_no = int(input("Enter task number to remove: "))

        if 1 <= task_no <= len(tasks):
            removed = tasks.pop(task_no - 1)
            save_tasks(tasks)
            print("Removed task:", removed)
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# Main program
tasks = load_tasks()

while True:
    print("\n===== TO-DO LIST APPLICATION =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task(tasks)

    elif choice == "2":
        view_tasks(tasks)

    elif choice == "3":
        remove_task(tasks)

    elif choice == "4":
        print("Thank you for using To-Do List!")
        break

    else:
        print("Invalid choice! Please try again.")
