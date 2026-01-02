from src.models.task import Task

def test_task_instantiation():
    task = Task(id=1, title="Test Task", description="Desc")
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Desc"
    assert task.completed is False

def test_task_default_values():
    task = Task(id=1, title="Test Task")
    assert task.description == ""
    assert task.completed is False
