"""
Unit tests for TodoService class.

These tests verify the functionality of the todo service layer.
"""

import sys
import os
import unittest

# Add src directory to Python path to import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.todo_service import TodoService
from src.models.todo import TodoItem


class TestTodoService(unittest.TestCase):
    """
    Test cases for the TodoService class.
    """

    def setUp(self):
        """
        Set up a fresh TodoService for each test.
        """
        self.service = TodoService()

    def test_initial_state(self):
        """
        Test that TodoService starts with an empty todo list.
        """
        todos = self.service.get_all_todos()
        self.assertEqual(len(todos), 0)

    def test_add_todo_success(self):
        """
        Test adding a todo successfully.
        """
        todo = self.service.add_todo("Test task")

        self.assertIsInstance(todo, TodoItem)
        self.assertEqual(todo.id, 1)
        self.assertEqual(todo.title, "Test task")
        self.assertFalse(todo.completed)

        # Verify it's in the list
        todos = self.service.get_all_todos()
        self.assertEqual(len(todos), 1)
        self.assertEqual(todos[0].id, 1)

    def test_add_todo_with_empty_title_raises_error(self):
        """
        Test that adding a todo with empty title raises ValueError.
        """
        with self.assertRaises(ValueError):
            self.service.add_todo("")

    def test_add_todo_with_whitespace_only_title_raises_error(self):
        """
        Test that adding a todo with whitespace-only title raises ValueError.
        """
        with self.assertRaises(ValueError):
            self.service.add_todo("   ")

    def test_add_todo_with_long_title_raises_error(self):
        """
        Test that adding a todo with title exceeding 500 chars raises ValueError.
        """
        long_title = "A" * 501
        with self.assertRaises(ValueError):
            self.service.add_todo(long_title)

    def test_get_all_todos_empty_list(self):
        """
        Test getting all todos when the list is empty.
        """
        todos = self.service.get_all_todos()
        self.assertEqual(len(todos), 0)

    def test_get_all_todos_with_items(self):
        """
        Test getting all todos when the list has items.
        """
        self.service.add_todo("Task 1")
        self.service.add_todo("Task 2")

        todos = self.service.get_all_todos()
        self.assertEqual(len(todos), 2)
        self.assertEqual(todos[0].title, "Task 1")
        self.assertEqual(todos[1].title, "Task 2")

    def test_get_todo_by_id_found(self):
        """
        Test getting a todo by ID when it exists.
        """
        todo1 = self.service.add_todo("Task 1")
        todo2 = self.service.add_todo("Task 2")

        found_todo = self.service.get_todo_by_id(1)
        self.assertEqual(found_todo.id, todo1.id)
        self.assertEqual(found_todo.title, todo1.title)

        found_todo = self.service.get_todo_by_id(2)
        self.assertEqual(found_todo.id, todo2.id)
        self.assertEqual(found_todo.title, todo2.title)

    def test_get_todo_by_id_not_found(self):
        """
        Test getting a todo by ID when it doesn't exist.
        """
        self.service.add_todo("Task 1")

        found_todo = self.service.get_todo_by_id(999)
        self.assertIsNone(found_todo)

    def test_update_todo_success(self):
        """
        Test updating a todo's title successfully.
        """
        todo = self.service.add_todo("Original task")

        success = self.service.update_todo(1, "Updated task")
        self.assertTrue(success)

        # Verify the update
        updated_todo = self.service.get_todo_by_id(1)
        self.assertEqual(updated_todo.title, "Updated task")

    def test_update_todo_not_found(self):
        """
        Test updating a todo that doesn't exist.
        """
        self.service.add_todo("Task 1")

        success = self.service.update_todo(999, "Updated task")
        self.assertFalse(success)

    def test_update_todo_with_empty_title_raises_error(self):
        """
        Test that updating a todo with empty title raises ValueError.
        """
        self.service.add_todo("Original task")

        with self.assertRaises(ValueError):
            self.service.update_todo(1, "")

    def test_update_todo_with_long_title_raises_error(self):
        """
        Test that updating a todo with long title raises ValueError.
        """
        self.service.add_todo("Original task")

        long_title = "A" * 501
        with self.assertRaises(ValueError):
            self.service.update_todo(1, long_title)

    def test_mark_todo_complete_success(self):
        """
        Test marking a todo as complete successfully.
        """
        todo = self.service.add_todo("Task 1")
        self.assertFalse(todo.completed)

        success = self.service.mark_todo_complete(1)
        self.assertTrue(success)

        # Verify the update
        updated_todo = self.service.get_todo_by_id(1)
        self.assertTrue(updated_todo.completed)

    def test_mark_todo_complete_not_found(self):
        """
        Test marking complete on a todo that doesn't exist.
        """
        self.service.add_todo("Task 1")

        success = self.service.mark_todo_complete(999)
        self.assertFalse(success)

    def test_mark_todo_incomplete_success(self):
        """
        Test marking a todo as incomplete successfully.
        """
        todo = self.service.add_todo("Task 1")
        todo.completed = True
        self.assertTrue(todo.completed)

        success = self.service.mark_todo_incomplete(1)
        self.assertTrue(success)

        # Verify the update
        updated_todo = self.service.get_todo_by_id(1)
        self.assertFalse(updated_todo.completed)

    def test_mark_todo_incomplete_not_found(self):
        """
        Test marking incomplete on a todo that doesn't exist.
        """
        self.service.add_todo("Task 1")

        success = self.service.mark_todo_incomplete(999)
        self.assertFalse(success)

    def test_delete_todo_success(self):
        """
        Test deleting a todo successfully.
        """
        todo = self.service.add_todo("Task 1")
        self.assertEqual(len(self.service.get_all_todos()), 1)

        success = self.service.delete_todo(1)
        self.assertTrue(success)
        self.assertEqual(len(self.service.get_all_todos()), 0)

    def test_delete_todo_not_found(self):
        """
        Test deleting a todo that doesn't exist.
        """
        self.service.add_todo("Task 1")

        success = self.service.delete_todo(999)
        self.assertFalse(success)
        self.assertEqual(len(self.service.get_all_todos()), 1)


if __name__ == '__main__':
    unittest.main()