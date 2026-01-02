"""
Repository pattern implementation for the task management application.

This module provides an in-memory storage solution for tasks.
"""

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Task:
    """Represents a single task in the system."""
    id: int
    title: str
    description: str = ""
    completed: bool = False


class TaskRepository:
    """Repository class for managing tasks in memory."""

    def __init__(self):
        """Initialize the repository with an empty list of tasks."""
        self._tasks: List[Task] = []
        self._next_id = 1

    def add(self, title: str, description: str = "") -> Task:
        """Add a new task to the repository."""
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description.strip(),
            completed=False
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all(self) -> List[Task]:
        """Get all tasks from the repository."""
        return self._tasks.copy()

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update(self, task_id: int, title: str = None, description: str = None) -> bool:
        """Update a task's title and/or description."""
        task = self.get_by_id(task_id)
        if not task:
            return False

        if title is not None:
            task.title = title.strip() if title.strip() else task.title

        if description is not None:
            task.description = description.strip()

        return True

    def delete(self, task_id: int) -> bool:
        """Delete a task by its ID."""
        task = self.get_by_id(task_id)
        if not task:
            return False

        self._tasks.remove(task)
        return True