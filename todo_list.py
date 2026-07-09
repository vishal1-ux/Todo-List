"""
Simple Todo List App - Beginners ke liye
Ye program aapko tasks add, view, complete aur delete karne deta hai.
"""

tasks = []  # Sare tasks yahan store honge (list of dictionaries)


def show_menu():
    print("\n===== TODO LIST =====")
    print("1. Task dekho (View tasks)")
    print("2. Naya task add karo (Add task)")
    print("3. Task complete karo (Mark as done)")
    print("4. Task delete karo (Delete task)")
    print("5. Exit")


def view_tasks():
    if not tasks:
        print("\nAbhi koi task nahi hai!")
        return

    print("\n--- Aapke Tasks ---")
    for index, task in enumerate(tasks, start=1):
        status = "[Done]" if task["done"] else "[Pending]"
        print(f"{index}. {task['name']} {status}")


def add_task():
    name = input("Naya task likho: ")
    tasks.append({"name": name, "done": False})
    print(f"Task '{name}' add ho gaya!")


def complete_task():
    view_tasks()
    if not tasks:
        return
    try:
        num = int(input("Kaunsa task complete karna hai? Number daalo: "))
        tasks[num - 1]["done"] = True
        print("Task complete mark ho gaya!")
    except (ValueError, IndexError):
        print("Galat number daala aapne. Dubara try karo.")


def delete_task():
    view_tasks()
    if not tasks:
        return
    try:
        num = int(input("Kaunsa task delete karna hai? Number daalo: "))
        removed = tasks.pop(num - 1)
        print(f"Task '{removed['name']}' delete ho gaya!")
    except (ValueError, IndexError):
        print("Galat number daala aapne. Dubara try karo.")


def main():
    while True:
        show_menu()
        choice = input("Apna choice daalo (1-5): ")

        if choice == "1":
            view_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Bye! Phir milenge.")
            break
        else:
            print("Galat choice. 1 se 5 ke beech mein number daalo.")


if __name__ == "__main__":
    main()
