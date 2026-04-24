from typing import List, Optional
from schemas import TaskCreate, TaskResponse

# Простое хранилище в памяти
tasks_db: List[TaskResponse] = []
current_id = 1

def create_task(task_data: TaskCreate) -> TaskResponse:
    global current_id
    new_task = TaskResponse(
        id=current_id,
        title=task_data.title,
        description=task_data.description,
        status=task_data.status
    )
    tasks_db.append(new_task)
    current_id += 1
    return new_task

def get_all_tasks() -> List[TaskResponse]:
    return tasks_db

def get_task_by_id(task_id: int) -> Optional[TaskResponse]:
    for task in tasks_db:
        if task.id == task_id:
            return task
    return None