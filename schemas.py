from pydantic import BaseModel, Field
from typing import Optional, Literal

# Допустимые статусы
TaskStatus = Literal["new", "in_progress", "done"]

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, description="Название задачи (обязательное)")
    description: Optional[str] = Field(None, description="Описание задачи")
    status: TaskStatus = Field(..., description="Статус: new, in_progress, done")

class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    status: TaskStatus