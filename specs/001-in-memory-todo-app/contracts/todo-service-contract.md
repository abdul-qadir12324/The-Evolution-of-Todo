# Todo Service Contract

## Overview
This document defines the internal service contract for the TodoService, which manages all todo operations in the in-memory console application.

## Service Interface: TodoService

### Methods

#### `add_todo(title: str) -> TodoItem`
**Purpose**: Creates a new todo item and adds it to the in-memory collection
**Parameters**:
- `title` (str): The description of the task to be added
**Returns**: TodoItem object with assigned ID and initial state
**Preconditions**:
- `title` is not empty or only whitespace
**Postconditions**:
- New TodoItem is added to the collection
- Item has a unique ID
- Item is initially marked as not completed
**Error conditions**:
- If title is invalid, raises ValueError

#### `get_all_todos() -> List[TodoItem]`
**Purpose**: Retrieves all todo items in the collection
**Parameters**: None
**Returns**: List of all TodoItem objects in the collection
**Preconditions**: None
**Postconditions**: Returns a snapshot of all current items
**Error conditions**: None

#### `get_todo_by_id(todo_id: int) -> Optional[TodoItem]`
**Purpose**: Retrieves a specific todo item by its ID
**Parameters**:
- `todo_id` (int): The ID of the todo item to retrieve
**Returns**: TodoItem object if found, None otherwise
**Preconditions**: None
**Postconditions**: Returns the requested item or None
**Error conditions**: None

#### `update_todo(todo_id: int, new_title: str) -> bool`
**Purpose**: Updates the title of an existing todo item
**Parameters**:
- `todo_id` (int): The ID of the todo item to update
- `new_title` (str): The new title for the todo item
**Returns**: True if update was successful, False if item not found
**Preconditions**:
- `new_title` is not empty or only whitespace
- Item with `todo_id` exists
**Postconditions**:
- Todo item's title is updated
- All other properties remain unchanged
**Error conditions**:
- If item doesn't exist, returns False
- If new_title is invalid, raises ValueError

#### `mark_todo_complete(todo_id: int) -> bool`
**Purpose**: Marks a todo item as completed
**Parameters**:
- `todo_id` (int): The ID of the todo item to mark complete
**Returns**: True if marking complete was successful, False if item not found
**Preconditions**: Item with `todo_id` exists
**Postconditions**:
- Todo item's completed status is set to True
- All other properties remain unchanged
**Error conditions**: If item doesn't exist, returns False

#### `mark_todo_incomplete(todo_id: int) -> bool`
**Purpose**: Marks a todo item as incomplete
**Parameters**:
- `todo_id` (int): The ID of the todo item to mark incomplete
**Returns**: True if marking incomplete was successful, False if item not found
**Preconditions**: Item with `todo_id` exists
**Postconditions**:
- Todo item's completed status is set to False
- All other properties remain unchanged
**Error conditions**: If item doesn't exist, returns False

#### `delete_todo(todo_id: int) -> bool`
**Purpose**: Removes a todo item from the collection
**Parameters**:
- `todo_id` (int): The ID of the todo item to delete
**Returns**: True if deletion was successful, False if item not found
**Preconditions**: Item with `todo_id` exists
**Postconditions**:
- Todo item is removed from the collection
- All references to the item are cleared
**Error conditions**: If item doesn't exist, returns False