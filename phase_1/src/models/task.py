from dataclasses import dataclass

@dataclass
class Task:
    """
    Represents a task in the todo list.
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False