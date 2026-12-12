FILE_NAME = "tasks.txt"
tasks = []

# Load existing tasks if the file already exists
try:
    with open(FILE_NAME, "r") as file:
        for line in file:
            clean_task = line.strip()
            if clean_task != "":
                tasks.append(clean_task)
except FileNotFoundError:
    pass


def save_tasks():
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


while True:
    print("\n--- To-Do List ---")
    print("1. View tasks")
    print("2. Add task")
    print("3. Remove task")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ").strip()

    if choice == "1":
        if len(tasks) == 0:
            print("No tasks yet.")
        else:
            for i in range(len(tasks)):
                print(str(i + 1) + ". " + tasks[i])

    elif choice == "2":
        new_task = input("Enter a task: ").strip()
        if new_task != "":
            tasks.append(new_task)
            save_tasks()
            print("Task added!")
        else:
            print("Task cannot be empty.")

    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to remove.")
        else:
            for i in range(len(tasks)):
                print(str(i + 1) + ". " + tasks[i])
            num = input("Enter task number to remove: ").strip()
            if num.isdigit():
                index = int(num) - 1
                if 0 <= index < len(tasks):
                    removed = tasks.pop(index)
                    save_tasks()
                    print("Removed:", removed)
                else:
                    print("Invalid task number.")
            else:
                print("Please enter a valid number.")

    elif choice == "4":
        save_tasks()
        print("Goodbye!")
        break

    else:
        print("Please choose 1, 2, 3, or 4.")