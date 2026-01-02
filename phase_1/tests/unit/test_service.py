import pytest
from src.services.task_service import TaskService

def test_add_task():
    service = TaskService()
    task = service.add_task("New Task", "Description")
    assert task.id == 1
    assert task.title == "New Task"
    assert task.description == "Description"
    assert len(service.tasks) == 1

def test_add_task_empty_title_raises_error():
    service = TaskService()
    with pytest.raises(ValueError):
        service.add_task("")

def test_get_all_tasks():
    service = TaskService()
    service.add_task("T1")
    service.add_task("T2")
    tasks = service.get_all_tasks()
    assert len(tasks) == 2
    assert tasks[0].title == "T1"
    assert tasks[1].title == "T2"

def test_get_all_tasks_returns_copy():
    service = TaskService()
    service.add_task("T1")
    tasks = service.get_all_tasks()
    tasks.clear()
    assert len(service.tasks) == 1

def test_update_task():
    service = TaskService()
    task = service.add_task("Old Title", "Old Desc")
    updated = service.update_task(task.id, title="New Title", description="New Desc")
    assert updated.title == "New Title"
    assert updated.description == "New Desc"
    assert updated.id == task.id

def test_update_task_partial():
    service = TaskService()
    task = service.add_task("Old Title", "Old Desc")
    updated = service.update_task(task.id, title="New Title")
    assert updated.title == "New Title"
    assert updated.description == "Old Desc"

def test_update_task_not_found():
    service = TaskService()
    with pytest.raises(ValueError):
        service.update_task(999, title="New")

def test_complete_task():
    service = TaskService()
    task = service.add_task("Title")
    completed = service.complete_task(task.id)
    assert completed.completed is True
    assert completed.id == task.id

def test_complete_task_not_found():
    service = TaskService()
    with pytest.raises(ValueError):
        service.complete_task(999)

def test_delete_task():
    service = TaskService()
    task = service.add_task("Title")
    service.delete_task(task.id)
    assert len(service.tasks) == 0

def test_delete_task_not_found():
    service = TaskService()
    with pytest.raises(ValueError):
        service.delete_task(999)
