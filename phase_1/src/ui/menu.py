import sys
from typing import Optional
from services.task_service import TaskService

class Menu:
    def __init__(self):
        self.task_service = TaskService()

    def display_main_menu(self):
        print("\n--- Todo Console App ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Complete Task")
        print("5. Delete Task")
        print("6. Exit")

    def get_valid_int(self, prompt: str) -> Optional[int]:
        while True:
            value = input(prompt).strip()
            if not value:
                return None
            try:
                return int(value)
            except ValueError:
                print("Invalid input. Please enter a number.")

    def add_task_prompt(self):
        print("\n--- Add Task ---")
        title = input("Enter task title: ").strip()
        description = input("Enter task description (optional): ").strip()
        try:
            task = self.task_service.add_task(title, description)
            print(f"Task created successfully: ID {task.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def display_tasks(self):
        tasks = self.task_service.get_all_tasks()
        print("\n--- Tasks ---")
        if not tasks:
            print("No tasks found.")
        else:
            print(f"{ 'ID':<5} {'Title':<20} {'Status':<10}")
            print("-" * 40)
            for task in tasks:
                status = "Done" if task.completed else "Pending"
                print(f"{task.id:<5} {task.title:<20} {status:<10}")

    def update_task_prompt(self):
        print("\n--- Update Task ---")
        task_id = self.get_valid_int("Enter task ID to update: ")
        if task_id is None:
            print("ID cannot be empty.")
            return

        print("Leave blank to keep current value.")
        title = input("Enter new title: ").strip()
        description = input("Enter new description: ").strip()
        
        update_title = title if title else None
        update_desc = description if description else None

        try:
            task = self.task_service.update_task(task_id, title=update_title, description=update_desc)
            print(f"Task {task.id} updated successfully.")
        except ValueError as e:
            print(f"Error: {e}")

    def complete_task_prompt(self):
        print("\n--- Complete Task ---")
        task_id = self.get_valid_int("Enter task ID to complete: ")
        if task_id is None:
            print("ID cannot be empty.")
            return

        try:
            task = self.task_service.complete_task(task_id)
            print(f"Task {task.id} marked as complete.")
        except ValueError as e:
            print(f"Error: {e}")

    def delete_task_prompt(self):
        print("\n--- Delete Task ---")
        task_id = self.get_valid_int("Enter task ID to delete: ")
        if task_id is None:
            print("ID cannot be empty.")
            return

        try:
            self.task_service.delete_task(task_id)
            print(f"Task {task_id} deleted successfully.")
        except ValueError as e:
            print(f"Error: {e}")

    def run(self):
        while True:
            self.display_main_menu()
            choice = input("Select an option: ").strip()
            
            if choice == "1":
                self.add_task_prompt()
            elif choice == "2":
                self.display_tasks()
            elif choice == "3":
                self.update_task_prompt()
            elif choice == "4":
                self.complete_task_prompt()
            elif choice == "5":
                self.delete_task_prompt()
            elif choice == "6":
                print("Goodbye!")
                sys.exit(0)
            else:
                print("Invalid option, please try again.")
