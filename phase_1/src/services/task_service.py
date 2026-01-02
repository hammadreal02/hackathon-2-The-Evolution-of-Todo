from typing import List, Optional
from models.task import Task

class TaskService:
    """
    Service class for managing tasks.
    """
    def __init__(self):
        self.tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task.
        
        Args:
            title: The title of the task.
            description: The description of the task.
            
        Returns:
            The created Task object.
            
        Raises:
            ValueError: If title is empty.
        """
        if not title:
            raise ValueError("Title cannot be empty")
        task = Task(id=self._next_id, title=title, description=description)
        self.tasks.append(task)
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a task by ID.
        
        Args:
            task_id: The ID of the task.
            
        Returns:
            The Task object if found, else None.
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.
        
        Returns:
            A list of all Task objects.
        """
        return self.tasks.copy()

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task:
        """
        Update a task.
        
        Args:
            task_id: The ID of the task to update.
            title: The new title (optional).
            description: The new description (optional).
            
        Returns:
            The updated Task object.
            
        Raises:
            ValueError: If task not found or title is empty (if provided).
        """
        for task in self.tasks:
            if task.id == task_id:
                if title is not None:
                    if not title:
                         raise ValueError("Title cannot be empty")
                    task.title = title
                if description is not None:
                    task.description = description
                return task
        raise ValueError(f"Task with ID {task_id} not found")

    def complete_task(self, task_id: int) -> Task:
        """
        Mark a task as complete.
        
        Args:
            task_id: The ID of the task.
            
        Returns:
            The completed Task object.
            
        Raises:
            ValueError: If task not found.
        """
        for task in self.tasks:
            if task.id == task_id:
                task.completed = True
                return task
        raise ValueError(f"Task with ID {task_id} not found")

    def delete_task(self, task_id: int) -> None:
        """
        Delete a task.
        
        Args:
            task_id: The ID of the task.
            
        Raises:
            ValueError: If task not found.
        """
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                return
        raise ValueError(f"Task with ID {task_id} not found")