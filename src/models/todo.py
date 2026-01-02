"""
Todo models for the in-memory console todo application.

This module defines the core data structures for the todo application:
- TodoItem: Represents a single todo task
- TodoList: Collection of todo items stored in memory
"""

from datetime import datetime
from typing import List, Optional


class TodoItem:
    """
    Represents a single todo task in the system.

    Attributes:
        id (int): Sequential identifier for the todo item (auto-generated)
        title (str): Text description of the task
        completed (bool): Status indicating whether the task is completed
        created_at (datetime): Timestamp when the item was created
    """

    def __init__(self, id: int, title: str, completed: bool = False):
        """
        Initialize a TodoItem instance.

        Args:
            id (int): Unique identifier for the todo item
            title (str): Text description of the task
            completed (bool): Completion status (default: False)
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")

        if len(title) > 500:
            raise ValueError("Title length exceeds maximum of 500 characters")

        self.id = id
        self.title = title.strip()
        self.completed = completed
        self.created_at = datetime.now()

    def __str__(self) -> str:
        """
        Return string representation of the todo item.

        Returns:
            str: Formatted string showing the todo item
        """
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.id}. {self.title}"

    def __repr__(self) -> str:
        """
        Return detailed string representation of the todo item.

        Returns:
            str: Detailed representation for debugging
        """
        return f"TodoItem(id={self.id}, title='{self.title}', completed={self.completed})"


class TodoList:
    """
    Collection of TodoItem entities stored in memory.

    Attributes:
        items (list): List of TodoItem objects
        next_id (int): Counter for generating unique IDs
    """

    def __init__(self):
        """
        Initialize an empty TodoList with ID counter starting at 1.
        """
        self.items: List[TodoItem] = []
        self.next_id = 1

    def add_item(self, title: str) -> TodoItem:
        """
        Creates and adds a new TodoItem to the list.

        Args:
            title (str): The title for the new todo item

        Returns:
            TodoItem: The newly created TodoItem

        Raises:
            ValueError: If title is invalid
        """
        new_item = TodoItem(self.next_id, title)
        self.items.append(new_item)
        self.next_id += 1
        return new_item

    def get_all_items(self) -> List[TodoItem]:
        """
        Returns all items in the list.

        Returns:
            list: List of all TodoItem objects
        """
        return self.items.copy()

    def get_item_by_id(self, id: int) -> Optional[TodoItem]:
        """
        Returns specific item or None if not found.

        Args:
            id (int): The ID of the todo item to retrieve

        Returns:
            TodoItem or None: The requested item or None if not found
        """
        for item in self.items:
            if item.id == id:
                return item
        return None

    def update_item(self, id: int, new_title: str) -> bool:
        """
        Updates an item's title, returns success.

        Args:
            id (int): The ID of the todo item to update
            new_title (str): The new title for the todo item

        Returns:
            bool: True if update was successful, False if item not found
        """
        if not new_title or not new_title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")

        if len(new_title) > 500:
            raise ValueError("Title length exceeds maximum of 500 characters")

        item = self.get_item_by_id(id)
        if item:
            item.title = new_title.strip()
            return True
        return False

    def mark_complete(self, id: int) -> bool:
        """
        Marks an item as complete, returns success.

        Args:
            id (int): The ID of the todo item to mark complete

        Returns:
            bool: True if marking complete was successful, False if item not found
        """
        item = self.get_item_by_id(id)
        if item:
            item.completed = True
            return True
        return False

    def mark_incomplete(self, id: int) -> bool:
        """
        Marks an item as incomplete, returns success.

        Args:
            id (int): The ID of the todo item to mark incomplete

        Returns:
            bool: True if marking incomplete was successful, False if item not found
        """
        item = self.get_item_by_id(id)
        if item:
            item.completed = False
            return True
        return False

    def delete_item(self, id: int) -> bool:
        """
        Removes an item from the list, returns success.

        Args:
            id (int): The ID of the todo item to delete

        Returns:
            bool: True if deletion was successful, False if item not found
        """
        item = self.get_item_by_id(id)
        if item:
            self.items.remove(item)
            return True
        return False