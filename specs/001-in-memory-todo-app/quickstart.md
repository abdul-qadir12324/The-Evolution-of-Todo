# Quickstart Guide: In-Memory Python Console Todo App

## Prerequisites
- Python 3.13 or higher
- No external dependencies required (uses standard library only)

## Setup
1. Clone or download the project
2. Navigate to the project directory
3. Run the application: `python src/main.py`

## Basic Usage

### Starting the Application
```bash
python src/main.py
```

### Available Commands
Once the application starts, you'll see a menu with the following options:

1. **Add Todo**: Enter a new task description to add to your list
2. **View Todos**: Display all current todo items with their completion status
3. **Update Todo**: Modify the description of an existing todo item
4. **Complete Todo**: Mark a todo item as completed
5. **Incomplete Todo**: Mark a todo item as not completed
6. **Delete Todo**: Remove a todo item from your list
7. **Exit**: Quit the application

### Example Workflow
1. Select "Add Todo" and enter "Buy groceries"
2. Select "Add Todo" and enter "Walk the dog"
3. Select "View Todos" to see both items in your list
4. Select "Complete Todo" and choose item #1 to mark "Buy groceries" as complete
5. Select "View Todos" to see the updated list with the completed item

## Development
To run the application in development mode:
```bash
python -m src.main
```

To run tests:
```bash
python -m unittest discover tests/
```

## Architecture
The application follows a clean architecture pattern:
- **Models** (`src/models/`): Define the TodoItem and TodoList data structures
- **Services** (`src/services/`): Handle business logic in TodoService
- **CLI** (`src/cli/`): Manage user interface and input/output
- **Main** (`src/main.py`): Application entry point and control flow