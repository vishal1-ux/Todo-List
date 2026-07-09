"""
Simple Todo List App - For Beginners
This program lets you add, view, complete, and delete tasks.
"""

tasks = []  # All tasks will be stored here (list of dictionaries)


def show_menu():
    print("\n===== TODO LIST =====")
    print("1. View tasks")
    print("2. Add a new task")
    print("3. Mark a task as done")
    print("4. Delete a task")
    print("5. Exit")


def view_tasks():
    if not tasks:
        print("\nNo tasks yet!")
        return

    print("\n--- Your Tasks ---")
    for index, task in enumerate(tasks, start=1):
        status = "[Done]" if task["done"] else "[Pending]"
        print(f"{index}. {task['name']} {status}")


def add_task():
    name = input("Enter a new task: ")
    tasks.append({"name": name, "done": False})
    print(f"Task '{name}' added!")


def complete_task():
    view_tasks()
    if not tasks:
        return
    try:
        num = int(input("Enter the task number to mark as done: "))
        tasks[num - 1]["done"] = True
        print("Task marked as done!")
    except (ValueError, IndexError):
        print("Invalid number. Please try again.")


def delete_task():
    view_tasks()
    if not tasks:
        return
    try:
        num = int(input("Enter the task number to delete: "))
        removed = tasks.pop(num - 1)
        print(f"Task '{removed['name']}' deleted!")
    except (ValueError, IndexError):
        print("Invalid number. Please try again.")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            view_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Bye! See you later.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()

