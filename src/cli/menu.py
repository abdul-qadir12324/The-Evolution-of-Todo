"""
CLI menu system for the in-memory console todo application.

This module handles the command-line interface and user interaction.
"""

from typing import Optional
from src.services.todo_service import TodoService


class TodoCLI:
    """
    Command-line interface for the todo application.

    This class manages user input, displays menus, and coordinates with
    the TodoService to perform todo operations.
    """

    def __init__(self):
        """
        Initialize the CLI with a TodoService instance.
        """
        self.service = TodoService()
        self.running = True

    def display_menu(self):
        """
        Display the main menu options to the user.
        """
        print("\n" + "="*40)
        print("         TODO APPLICATION MENU")
        print("="*40)
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Update Todo")
        print("4. Complete Todo")
        print("5. Incomplete Todo")
        print("6. Delete Todo")
        print("7. Exit")
        print("="*40)

    def get_user_choice(self) -> str:
        """
        Get and validate user menu choice.

        Returns:
            str: The user's menu choice
        """
        try:
            choice = input("Enter your choice (1-7): ").strip()
            if choice in ['1', '2', '3', '4', '5', '6', '7']:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")
                return self.get_user_choice()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting application...")
            return '7'  # Return exit option

    def handle_add_todo(self):
        """
        Handle the add todo functionality.
        """
        try:
            title = input("Enter todo title: ").strip()
            if not title:
                print("Error: Todo title cannot be empty.")
                return

            if len(title) > 500:
                print("Error: Todo title exceeds maximum length of 500 characters.")
                return

            todo = self.service.add_todo(title)
            print(f"✓ Added todo: '{todo.title}' with ID {todo.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_view_todos(self):
        """
        Handle the view todos functionality.
        """
        todos = self.service.get_all_todos()

        if not todos:
            print("\nNo todos found.")
            return

        print("\nYour Todos:")
        print("-" * 50)
        for todo in todos:
            status = "✓" if todo.completed else "○"
            print(f"[{status}] ID: {todo.id} | {todo.title}")
        print("-" * 50)
        print(f"Total: {len(todos)} todo(s)")

    def handle_update_todo(self):
        """
        Handle the update todo functionality.
        """
        try:
            if not self.service.get_all_todos():
                print("No todos available to update.")
                return

            self.handle_view_todos()
            todo_id_str = input("Enter the ID of the todo to update: ").strip()

            if not todo_id_str.isdigit():
                print("Error: Please enter a valid ID number.")
                return

            todo_id = int(todo_id_str)
            todo = self.service.get_todo_by_id(todo_id)

            if not todo:
                print(f"Error: No todo found with ID {todo_id}.")
                return

            new_title = input(f"Enter new title for '{todo.title}': ").strip()
            if not new_title:
                print("Error: Todo title cannot be empty.")
                return

            if len(new_title) > 500:
                print("Error: Todo title exceeds maximum length of 500 characters.")
                return

            success = self.service.update_todo(todo_id, new_title)
            if success:
                print(f"✓ Updated todo ID {todo_id} to '{new_title}'")
            else:
                print(f"Error: Failed to update todo ID {todo_id}")
        except ValueError as e:
            print(f"Error: {e}")
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")

    def handle_complete_todo(self):
        """
        Handle the complete todo functionality.
        """
        try:
            if not self.service.get_all_todos():
                print("No todos available to complete.")
                return

            self.handle_view_todos()
            todo_id_str = input("Enter the ID of the todo to mark complete: ").strip()

            if not todo_id_str.isdigit():
                print("Error: Please enter a valid ID number.")
                return

            todo_id = int(todo_id_str)
            todo = self.service.get_todo_by_id(todo_id)

            if not todo:
                print(f"Error: No todo found with ID {todo_id}.")
                return

            success = self.service.mark_todo_complete(todo_id)
            if success:
                print(f"✓ Marked todo ID {todo_id} as complete: '{todo.title}'")
            else:
                print(f"Error: Failed to mark todo ID {todo_id} as complete")
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")

    def handle_incomplete_todo(self):
        """
        Handle the incomplete todo functionality.
        """
        try:
            if not self.service.get_all_todos():
                print("No todos available to mark as incomplete.")
                return

            self.handle_view_todos()
            todo_id_str = input("Enter the ID of the todo to mark incomplete: ").strip()

            if not todo_id_str.isdigit():
                print("Error: Please enter a valid ID number.")
                return

            todo_id = int(todo_id_str)
            todo = self.service.get_todo_by_id(todo_id)

            if not todo:
                print(f"Error: No todo found with ID {todo_id}.")
                return

            success = self.service.mark_todo_incomplete(todo_id)
            if success:
                print(f"✓ Marked todo ID {todo_id} as incomplete: '{todo.title}'")
            else:
                print(f"Error: Failed to mark todo ID {todo_id} as incomplete")
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")

    def handle_delete_todo(self):
        """
        Handle the delete todo functionality.
        """
        try:
            if not self.service.get_all_todos():
                print("No todos available to delete.")
                return

            self.handle_view_todos()
            todo_id_str = input("Enter the ID of the todo to delete: ").strip()

            if not todo_id_str.isdigit():
                print("Error: Please enter a valid ID number.")
                return

            todo_id = int(todo_id_str)
            todo = self.service.get_todo_by_id(todo_id)

            if not todo:
                print(f"Error: No todo found with ID {todo_id}.")
                return

            confirm = input(f"Are you sure you want to delete '{todo.title}'? (y/N): ").strip().lower()
            if confirm in ['y', 'yes']:
                success = self.service.delete_todo(todo_id)
                if success:
                    print(f"✓ Deleted todo ID {todo_id}: '{todo.title}'")
                else:
                    print(f"Error: Failed to delete todo ID {todo_id}")
            else:
                print("Deletion cancelled.")
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")

    def handle_exit(self):
        """
        Handle the exit functionality.
        """
        print("Thank you for using the Todo Application. Goodbye!")
        self.running = False

    def run(self):
        """
        Main application loop that runs the CLI interface.
        """
        print("Welcome to the In-Memory Python Console Todo App!")

        while self.running:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == '1':
                self.handle_add_todo()
            elif choice == '2':
                self.handle_view_todos()
            elif choice == '3':
                self.handle_update_todo()
            elif choice == '4':
                self.handle_complete_todo()
            elif choice == '5':
                self.handle_incomplete_todo()
            elif choice == '6':
                self.handle_delete_todo()
            elif choice == '7':
                self.handle_exit()

            # Pause to let user see the result before showing menu again
            if self.running and choice != '7':
                input("\nPress Enter to continue...")