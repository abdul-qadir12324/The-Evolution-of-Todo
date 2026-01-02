"""
Unit tests for TodoItem and TodoList models.

These tests verify the functionality of the core data models.
"""

import sys
import os
import unittest
from datetime import datetime

# Add src directory to Python path to import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.models.todo import TodoItem, TodoList


class TestTodoItem(unittest.TestCase):
    """
    Test cases for the TodoItem class.
    """

    def test_create_todo_item_with_valid_title(self):
        """
        Test creating a TodoItem with a valid title.
        """
        item = TodoItem(1, "Test task")
        self.assertEqual(item.id, 1)
        self.assertEqual(item.title, "Test task")
        self.assertFalse(item.completed)
        self.assertIsInstance(item.created_at, datetime)

    def test_create_todo_item_with_completed_status(self):
        """
        Test creating a TodoItem with completed status.
        """
        item = TodoItem(1, "Test task", completed=True)
        self.assertEqual(item.id, 1)
        self.assertEqual(item.title, "Test task")
        self.assertTrue(item.completed)

    def test_create_todo_item_with_empty_title_raises_error(self):
        """
        Test that creating a TodoItem with empty title raises ValueError.
        """
        with self.assertRaises(ValueError):
            TodoItem(1, "")

    def test_create_todo_item_with_whitespace_only_title_raises_error(self):
        """
        Test that creating a TodoItem with whitespace-only title raises ValueError.
        """
        with self.assertRaises(ValueError):
            TodoItem(1, "   ")

    def test_create_todo_item_with_long_title_raises_error(self):
        """
        Test that creating a TodoItem with title exceeding 500 chars raises ValueError.
        """
        long_title = "A" * 501
        with self.assertRaises(ValueError):
            TodoItem(1, long_title)

    def test_string_representation(self):
        """
        Test the string representation of TodoItem.
        """
        item = TodoItem(1, "Test task")
        expected = "[○] 1. Test task"
        self.assertEqual(str(item), expected)

        item.completed = True
        expected = "[✓] 1. Test task"
        self.assertEqual(str(item), expected)

    def test_repr_representation(self):
        """
        Test the detailed representation of TodoItem.
        """
        item = TodoItem(1, "Test task", completed=True)
        expected = "TodoItem(id=1, title='Test task', completed=True)"
        self.assertEqual(repr(item), expected)


class TestTodoList(unittest.TestCase):
    """
    Test cases for the TodoList class.
    """

    def setUp(self):
        """
        Set up a fresh TodoList for each test.
        """
        self.todo_list = TodoList()

    def test_initial_state(self):
        """
        Test that TodoList starts empty with next_id of 1.
        """
        self.assertEqual(len(self.todo_list.items), 0)
        self.assertEqual(self.todo_list.next_id, 1)

    def test_add_item(self):
        """
        Test adding an item to the TodoList.
        """
        item = self.todo_list.add_item("Test task")
        self.assertEqual(len(self.todo_list.items), 1)
        self.assertEqual(item.id, 1)
        self.assertEqual(item.title, "Test task")
        self.assertEqual(self.todo_list.next_id, 2)

    def test_add_item_with_long_title_raises_error(self):
        """
        Test that adding an item with a long title raises ValueError.
        """
        long_title = "A" * 501
        with self.assertRaises(ValueError):
            self.todo_list.add_item(long_title)

    def test_get_all_items(self):
        """
        Test retrieving all items from the TodoList.
        """
        self.todo_list.add_item("Task 1")
        self.todo_list.add_item("Task 2")

        items = self.todo_list.get_all_items()
        self.assertEqual(len(items), 2)
        # Verify it returns a copy by modifying the list
        items.clear()
        # Original list should still have items
        self.assertEqual(len(self.todo_list.items), 2)

    def test_get_item_by_id_found(self):
        """
        Test retrieving an item by its ID when it exists.
        """
        item1 = self.todo_list.add_item("Task 1")
        item2 = self.todo_list.add_item("Task 2")

        found_item = self.todo_list.get_item_by_id(1)
        self.assertEqual(found_item.id, item1.id)
        self.assertEqual(found_item.title, item1.title)

        found_item = self.todo_list.get_item_by_id(2)
        self.assertEqual(found_item.id, item2.id)
        self.assertEqual(found_item.title, item2.title)

    def test_get_item_by_id_not_found(self):
        """
        Test retrieving an item by its ID when it doesn't exist.
        """
        self.todo_list.add_item("Task 1")

        found_item = self.todo_list.get_item_by_id(999)
        self.assertIsNone(found_item)

    def test_update_item_success(self):
        """
        Test updating an item's title successfully.
        """
        item = self.todo_list.add_item("Original task")

        success = self.todo_list.update_item(1, "Updated task")
        self.assertTrue(success)
        self.assertEqual(item.title, "Updated task")

    def test_update_item_not_found(self):
        """
        Test updating an item that doesn't exist.
        """
        self.todo_list.add_item("Task 1")

        success = self.todo_list.update_item(999, "Updated task")
        self.assertFalse(success)

    def test_update_item_with_empty_title_raises_error(self):
        """
        Test that updating an item with empty title raises ValueError.
        """
        self.todo_list.add_item("Original task")

        with self.assertRaises(ValueError):
            self.todo_list.update_item(1, "")

    def test_update_item_with_long_title_raises_error(self):
        """
        Test that updating an item with long title raises ValueError.
        """
        self.todo_list.add_item("Original task")

        long_title = "A" * 501
        with self.assertRaises(ValueError):
            self.todo_list.update_item(1, long_title)

    def test_mark_complete_success(self):
        """
        Test marking an item as complete successfully.
        """
        item = self.todo_list.add_item("Task 1")
        self.assertFalse(item.completed)

        success = self.todo_list.mark_complete(1)
        self.assertTrue(success)
        self.assertTrue(item.completed)

    def test_mark_complete_not_found(self):
        """
        Test marking complete on an item that doesn't exist.
        """
        self.todo_list.add_item("Task 1")

        success = self.todo_list.mark_complete(999)
        self.assertFalse(success)

    def test_mark_incomplete_success(self):
        """
        Test marking an item as incomplete successfully.
        """
        item = self.todo_list.add_item("Task 1")
        item.completed = True
        self.assertTrue(item.completed)

        success = self.todo_list.mark_incomplete(1)
        self.assertTrue(success)
        self.assertFalse(item.completed)

    def test_mark_incomplete_not_found(self):
        """
        Test marking incomplete on an item that doesn't exist.
        """
        self.todo_list.add_item("Task 1")

        success = self.todo_list.mark_incomplete(999)
        self.assertFalse(success)

    def test_delete_item_success(self):
        """
        Test deleting an item successfully.
        """
        item = self.todo_list.add_item("Task 1")
        self.assertEqual(len(self.todo_list.items), 1)

        success = self.todo_list.delete_item(1)
        self.assertTrue(success)
        self.assertEqual(len(self.todo_list.items), 0)

    def test_delete_item_not_found(self):
        """
        Test deleting an item that doesn't exist.
        """
        self.todo_list.add_item("Task 1")

        success = self.todo_list.delete_item(999)
        self.assertFalse(success)
        self.assertEqual(len(self.todo_list.items), 1)


if __name__ == '__main__':
    unittest.main()