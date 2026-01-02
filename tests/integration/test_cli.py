"""
Integration tests for the CLI functionality.

These tests verify that the CLI layer works correctly with the service layer.
"""

import sys
import os
import unittest
from unittest.mock import patch, MagicMock
from io import StringIO

# Add src directory to Python path to import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.cli.menu import TodoCLI


class TestCLIFunctionality(unittest.TestCase):
    """
    Test cases for CLI functionality.
    """

    def setUp(self):
        """
        Set up a fresh TodoCLI for each test.
        """
        self.cli = TodoCLI()

    @patch('builtins.input', side_effect=['Test task for CLI'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_todo_through_cli(self, mock_stdout, mock_input):
        """
        Test adding a todo through the CLI interface.
        """
        # Test the handle_add_todo method
        self.cli.handle_add_todo()

        # Verify the todo was added
        todos = self.cli.service.get_all_todos()
        self.assertEqual(len(todos), 1)
        self.assertEqual(todos[0].title, "Test task for CLI")

    @patch('builtins.input', side_effect=[''])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_empty_todo_through_cli(self, mock_stdout, mock_input):
        """
        Test adding an empty todo through the CLI interface.
        """
        # Test the handle_add_todo method with empty input
        self.cli.handle_add_todo()

        # Verify the error message was printed
        output = mock_stdout.getvalue()
        self.assertIn("Error: Todo title cannot be empty", output)

        # Verify no todo was added
        todos = self.cli.service.get_all_todos()
        self.assertEqual(len(todos), 0)

    @patch('builtins.input', side_effect=['Test task', '2'])  # Add task then view
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_and_view_todos_through_cli(self, mock_stdout, mock_input):
        """
        Test adding and viewing todos through the CLI interface.
        """
        # Add a todo
        self.cli.handle_add_todo()

        # Reset input for viewing
        with patch('builtins.input', side_effect=['']):
            self.cli.handle_view_todos()

        # Verify the todo is in the list
        output = mock_stdout.getvalue()
        self.assertIn("Test task", output)
        self.assertIn("Total: 1 todo(s)", output)


class TestTodoServiceIntegration(unittest.TestCase):
    """
    Test cases for TodoService integration.
    """

    def setUp(self):
        """
        Set up a fresh TodoCLI for each test (using its service).
        """
        self.cli = TodoCLI()

    def test_add_and_retrieve_todo(self):
        """
        Test adding a todo and retrieving it through the service.
        """
        # Add a todo
        added_todo = self.cli.service.add_todo("Integration test task")

        # Retrieve all todos
        todos = self.cli.service.get_all_todos()

        # Verify
        self.assertEqual(len(todos), 1)
        self.assertEqual(todos[0].id, added_todo.id)
        self.assertEqual(todos[0].title, "Integration test task")
        self.assertFalse(todos[0].completed)

    def test_add_update_and_retrieve_todo(self):
        """
        Test adding, updating, and retrieving a todo through the service.
        """
        # Add a todo
        added_todo = self.cli.service.add_todo("Original task")
        original_id = added_todo.id

        # Update the todo
        success = self.cli.service.update_todo(original_id, "Updated task")
        self.assertTrue(success)

        # Retrieve the updated todo
        retrieved_todo = self.cli.service.get_todo_by_id(original_id)

        # Verify
        self.assertEqual(retrieved_todo.title, "Updated task")

    def test_add_complete_and_verify_todo(self):
        """
        Test adding, completing, and verifying a todo through the service.
        """
        # Add a todo
        added_todo = self.cli.service.add_todo("Task to complete")
        todo_id = added_todo.id

        # Verify it's not completed initially
        retrieved_todo = self.cli.service.get_todo_by_id(todo_id)
        self.assertFalse(retrieved_todo.completed)

        # Mark as complete
        success = self.cli.service.mark_todo_complete(todo_id)
        self.assertTrue(success)

        # Verify it's now completed
        retrieved_todo = self.cli.service.get_todo_by_id(todo_id)
        self.assertTrue(retrieved_todo.completed)

    def test_add_delete_and_verify_empty_list(self):
        """
        Test adding, deleting, and verifying empty list through the service.
        """
        # Add a todo
        added_todo = self.cli.service.add_todo("Task to delete")
        todo_id = added_todo.id

        # Verify it exists
        self.assertIsNotNone(self.cli.service.get_todo_by_id(todo_id))
        self.assertEqual(len(self.cli.service.get_all_todos()), 1)

        # Delete the todo
        success = self.cli.service.delete_todo(todo_id)
        self.assertTrue(success)

        # Verify it's gone
        self.assertIsNone(self.cli.service.get_todo_by_id(todo_id))
        self.assertEqual(len(self.cli.service.get_all_todos()), 0)


if __name__ == '__main__':
    unittest.main()