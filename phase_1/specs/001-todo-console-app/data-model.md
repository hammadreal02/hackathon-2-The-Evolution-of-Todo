# Data Model & Interfaces: Todo Console App

**Feature**: `001-todo-console-app`

## Entities

### Task
Represents a single item of work to be tracked.

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `id` | `int` | Yes | *Auto-gen* | Unique identifier. Sequential, starts at 1. |
| `title` | `str` | Yes | - | Brief summary of the task. Cannot be empty. |
| `description` | `str` | No | `""` | Detailed explanation. |
| `completed` | `bool` | Yes | `False` | Status of the task. |

## Interfaces (Service Layer)

The application will follow a clean architecture. The `TaskService` will implement the following operations:

```python
from typing import List, Optional
from src.models.task import Task

class TaskService:
    def add_task(self, title: str, description: str = "") -> Task:
        """
        Creates a new task with unique ID.
        Raises ValueError if title is empty.
        """
        pass

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieves a task by ID. Returns None if not found.
        """
        pass

    def get_all_tasks(self) -> List[Task]:
        """
        Returns all tasks in order of creation.
        """
        pass

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task:
        """
        Updates fields of an existing task.
        Raises ValueError if task_id not found.
        """
        pass

    def complete_task(self, task_id: int) -> Task:
        """
        Marks a task as completed.
        Raises ValueError if task_id not found.
        """
        pass

    def delete_task(self, task_id: int) -> None:
        """
        Removes a task from storage.
        Raises ValueError if task_id not found.
        """
        pass
```
