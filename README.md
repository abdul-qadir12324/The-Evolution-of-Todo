# In-Memory Python Console Todo App

A simple, educational console-based todo application built with Python, designed for learning CLI development patterns.

## Features

- Add, view, update, complete, and delete todo items
- In-memory storage (no persistence)
- Simple command-line interface
- Educational focus on clean Python code

## Requirements

- Python 3.13 or higher

## Usage

To run the application:

```bash
python src/main.py
```

## Project Structure

- `src/models/` - Data models (TodoItem, TodoList)
- `src/services/` - Business logic (TodoService)
- `src/cli/` - Command-line interface
- `tests/unit/` - Unit tests
- `tests/integration/` - Integration tests

## Development

This project follows a clean architecture pattern with separation of concerns between models, services, and CLI interface.