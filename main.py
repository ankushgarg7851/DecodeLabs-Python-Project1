import json
import os

tasks = []


# Load tasks if file exists
if os.path.exists("tasks.json"):
    with open("tasks.json", "r") as file:
        tasks = json.load(file)


while True:

    print("\n========== TO DO LIST ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task Complete")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. Show Statistics")
    print("7. Save and Exit")

    choice = input("Enter your choice: ")

    # Add Task
    if choice == "1":

        title = input("Enter task name: ")
        priority = input("Enter priority (High/Medium/Low): ")

        task = {
            "title": title,
            "priority": priority,
            "completed": False
        }

        tasks.append(task)

        print("Task added successfully!")

    # View Tasks
    elif choice == "2":

        if len(tasks) == 0:
            print("No tasks available.")

        else:

            print("\nYour Tasks:\n")

            for index, task in enumerate(tasks, start=1):

                status = "Completed" if task["completed"] else "Pending"

                print(
                    f"{index}. {task['title']} | "
                    f"Priority: {task['priority']} | "
                    f"Status: {status}"
                )

    # Mark Complete
    elif choice == "3":

        if len(tasks) == 0:
            print("No tasks available.")

        else:

            try:

                task_number = int(input("Enter task number: "))

                tasks[task_number - 1]["completed"] = True

                print("Task marked as completed!")

            except:
                print("Invalid task number.")

    # Delete Task
    elif choice == "4":

        if len(tasks) == 0:
            print("No tasks available.")

        else:

            try:

                task_number = int(input("Enter task number to delete: "))

                removed_task = tasks.pop(task_number - 1)

                print(f"{removed_task['title']} deleted.")

            except:
                print("Invalid task number.")

    # Search Task
    elif choice == "5":

        keyword = input("Enter keyword to search: ")

        found = False

        for task in tasks:

            if keyword.lower() in task["title"].lower():

                status = "Completed" if task["completed"] else "Pending"

                print(
                    f"{task['title']} | "
                    f"Priority: {task['priority']} | "
                    f"Status: {status}"
                )

                found = True

        if not found:
            print("No matching task found.")

    # Statistics
    elif choice == "6":

        total_tasks = len(tasks)

        completed_tasks = 0

        for task in tasks:

            if task["completed"]:
                completed_tasks += 1

        pending_tasks = total_tasks - completed_tasks

        print("\n===== STATISTICS =====")
        print("Total Tasks :", total_tasks)
        print("Completed   :", completed_tasks)
        print("Pending     :", pending_tasks)

    # Save and Exit
    elif choice == "7":

        with open("tasks.json", "w") as file:

            json.dump(tasks, file, indent=4)

        print("Tasks saved successfully.")
        print("Goodbye!")

        break

    else:

        print("Invalid choice. Please try again.")