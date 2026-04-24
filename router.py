from fastapi import APIRouter, HTTPException
from schemas import TaskCreate, TaskResponse
from service import create_task, get_all_tasks, get_task_by_id

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.post("/", response_model=TaskResponse, status_code=201)
def create_new_task(task: TaskCreate):
    """Создать новую задачу"""
    return create_task(task)

@router.get("/", response_model=list[TaskResponse])
def read_tasks():
    """Получить список всех задач"""
    return get_all_tasks()

@router.get("/{task_id}", response_model=TaskResponse)
def read_task(task_id: int):
    """Получить задачу по ID"""
    task = get_task_by_id(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return task