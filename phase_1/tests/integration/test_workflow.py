import pytest
from src.services.task_service import TaskService

def test_full_workflow():
    service = TaskService()
    
    # 1. Add
    task = service.add_task("Buy Milk")
    assert task.id == 1
    
    # 2. Update
    service.update_task(1, description="2% Fat")
    t = service.get_task(1)
    assert t.description == "2% Fat"
    
    # 3. Complete
    service.complete_task(1)
    assert service.get_task(1).completed is True
    
    # 4. Delete
    service.delete_task(1)
    assert len(service.get_all_tasks()) == 0
    assert service.get_task(1) is None
