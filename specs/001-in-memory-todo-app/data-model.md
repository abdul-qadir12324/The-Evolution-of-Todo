# Data Model: In-Memory Python Console Todo App

## TodoItem Entity

**Description**: Represents a single todo task in the system

**Fields**:
- `id` (int): Sequential identifier for the todo item (auto-generated)
- `title` (str): Text description of the task
- `completed` (bool): Status indicating whether the task is completed (default: False)
- `created_at` (datetime): Timestamp when the item was created

**Validation Rules**:
- `title` must not be empty or contain only whitespace
- `title` length should be reasonable (e.g., max 500 characters)
- `id` must be unique within the todo list
- `completed` is a boolean value only

**State Transitions**:
- `completed` can transition from False to True (mark complete)
- `completed` can transition from True to False (mark incomplete)

## TodoList Entity

**Description**: Collection of TodoItem entities stored in memory

**Fields**:
- `items` (list): List of TodoItem objects
- `next_id` (int): Counter for generating unique IDs (starts at 1)

**Operations**:
- `add_item(title: str) -> TodoItem`: Creates and adds a new TodoItem to the list
- `get_all_items() -> list[TodoItem]`: Returns all items in the list
- `get_item_by_id(id: int) -> TodoItem or None`: Returns specific item or None if not found
- `update_item(id: int, new_title: str) -> bool`: Updates an item's title, returns success
- `mark_complete(id: int) -> bool`: Marks an item as complete, returns success
- `mark_incomplete(id: int) -> bool`: Marks an item as incomplete, returns success
- `delete_item(id: int) -> bool`: Removes an item from the list, returns success

**Validation Rules**:
- No duplicate IDs allowed
- Item must exist to be updated, completed, or deleted
- Title validation applied during add/update operations

**State Transitions**:
- Items can be added to the list
- Items can change completion status
- Items can be removed from the list