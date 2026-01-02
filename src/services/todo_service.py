"""
Todo service for the in-memory console todo application.

This module defines the business logic for todo operations:
- Adding, viewing, updating, completing, and deleting todo items
"""

from typing import List, Optional
from src.models.todo import TodoItem, TodoList


class TodoService:
    """
    Service class that handles all todo operations in the in-memory collection.

    This service acts as an interface between the CLI layer and the data models,
    implementing the business logic for all todo operations.
    """

    def __init__(self):
        """
        Initialize the TodoService with an empty TodoList.
        """
        self.todo_list = TodoList()

    def add_todo(self, title: str) -> TodoItem:
        """
        Creates a new todo item and adds it to the in-memory collection.

        Args:
            title (str): The description of the task to be added

        Returns:
            TodoItem: TodoItem object with assigned ID and initial state

        Raises:
            ValueError: If title is invalid
        """
        return self.todo_list.add_item(title)

    def get_all_todos(self) -> List[TodoItem]:
        """
        Retrieves all todo items in the collection.

        Returns:
            List[TodoItem]: List of all TodoItem objects in the collection
        """
        return self.todo_list.get_all_items()

    def get_todo_by_id(self, todo_id: int) -> Optional[TodoItem]:
        """
        Retrieves a specific todo item by its ID.

        Args:
            todo_id (int): The ID of the todo item to retrieve

        Returns:
            Optional[TodoItem]: TodoItem object if found, None otherwise
        """
        return self.todo_list.get_item_by_id(todo_id)

    def update_todo(self, todo_id: int, new_title: str) -> bool:
        """
        Updates the title of an existing todo item.

        Args:
            todo_id (int): The ID of the todo item to update
            new_title (str): The new title for the todo item

        Returns:
            bool: True if update was successful, False if item not found

        Raises:
            ValueError: If new_title is invalid
        """
        return self.todo_list.update_item(todo_id, new_title)

    def mark_todo_complete(self, todo_id: int) -> bool:
        """
        Marks a todo item as completed.

        Args:
            todo_id (int): The ID of the todo item to mark complete

        Returns:
            bool: True if marking complete was successful, False if item not found
        """
        return self.todo_list.mark_complete(todo_id)

    def mark_todo_incomplete(self, todo_id: int) -> bool:
        """
        Marks a todo item as incomplete.

        Args:
            todo_id (int): The ID of the todo item to mark incomplete

        Returns:
            bool: True if marking incomplete was successful, False if item not found
        """
        return self.todo_list.mark_incomplete(todo_id)

    def delete_todo(self, todo_id: int) -> bool:
        """
        Removes a todo item from the collection.

        Args:
            todo_id (int): The ID of the todo item to delete

        Returns:
            bool: True if deletion was successful, False if item not found
        """
        return self.todo_list.delete_item(todo_id)