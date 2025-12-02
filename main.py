"""
Task Manager API - A simple CRUD API built with FastAPI
Demonstrates REST API design, data validation, and API documentation
"""

from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum

# Initialize FastAPI app
app = FastAPI(
    title="Task Manager API",
    description="A clean REST API for managing tasks with full CRUD operations",
    version="1.0.0",
    docs_url="/docs",  # Swagger UI
    redoc_url="/redoc"  # ReDoc
)

# Enums for validation
class TaskStatus(str, Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"

class TaskPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

# Pydantic models for request/response validation
class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=100, description="Task title")
    description: Optional[str] = Field(None, max_length=500, description="Task description")
    status: TaskStatus = Field(default=TaskStatus.TODO, description="Task status")
    priority: TaskPriority = Field(default=TaskPriority.MEDIUM, description="Task priority")

class TaskCreate(TaskBase):
    """Model for creating a new task"""
    pass

class TaskUpdate(BaseModel):
    """Model for updating a task (all fields optional)"""
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None

class Task(TaskBase):
    """Complete task model with ID and timestamp"""
    id: int
    created_at: str
    updated_at: str

    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "title": "Complete Upwork profile",
                "description": "Add portfolio projects and set hourly rate",
                "status": "in_progress",
                "priority": "high",
                "created_at": "2025-11-20T18:00:00",
                "updated_at": "2025-11-20T18:00:00"
            }
        }

# In-memory storage (resets when server restarts)
tasks_db = {}
next_id = 1

# Helper function to generate timestamp
def get_timestamp() -> str:
    return datetime.now().isoformat()

# Root endpoint
@app.get("/", tags=["Root"])
async def root():
    """Welcome endpoint with API information"""
    return {
        "message": "Welcome to Task Manager API!",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "GET /tasks": "Get all tasks",
            "GET /tasks/{id}": "Get specific task",
            "POST /tasks": "Create new task",
            "PUT /tasks/{id}": "Update task",
            "DELETE /tasks/{id}": "Delete task"
        }
    }

# CREATE - Add a new task
@app.post(
    "/tasks",
    response_model=Task,
    status_code=status.HTTP_201_CREATED,
    tags=["Tasks"],
    summary="Create a new task"
)
async def create_task(task: TaskCreate):
    """
    Create a new task with the following information:
    - **title**: Task title (required, 1-100 characters)
    - **description**: Task description (optional, max 500 characters)
    - **status**: Task status (todo, in_progress, completed) - defaults to 'todo'
    - **priority**: Task priority (low, medium, high) - defaults to 'medium'
    """
    global next_id
    
    timestamp = get_timestamp()
    new_task = Task(
        id=next_id,
        title=task.title,
        description=task.description,
        status=task.status,
        priority=task.priority,
        created_at=timestamp,
        updated_at=timestamp
    )
    
    tasks_db[next_id] = new_task
    next_id += 1
    
    return new_task

# READ - Get all tasks
@app.get(
    "/tasks",
    response_model=List[Task],
    tags=["Tasks"],
    summary="Get all tasks"
)
async def get_all_tasks(
    status: Optional[TaskStatus] = None,
    priority: Optional[TaskPriority] = None
):
    """
    Retrieve all tasks, with optional filtering:
    - **status**: Filter by status (todo, in_progress, completed)
    - **priority**: Filter by priority (low, medium, high)
    """
    tasks_list = list(tasks_db.values())
    
    # Apply filters if provided
    if status:
        tasks_list = [t for t in tasks_list if t.status == status]
    if priority:
        tasks_list = [t for t in tasks_list if t.priority == priority]
    
    return tasks_list

# READ - Get single task by ID
@app.get(
    "/tasks/{task_id}",
    response_model=Task,
    tags=["Tasks"],
    summary="Get a specific task"
)
async def get_task(task_id: int):
    """
    Retrieve a specific task by its ID.
    Returns 404 if task doesn't exist.
    """
    if task_id not in tasks_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found"
        )
    
    return tasks_db[task_id]

# UPDATE - Modify an existing task
@app.put(
    "/tasks/{task_id}",
    response_model=Task,
    tags=["Tasks"],
    summary="Update a task"
)
async def update_task(task_id: int, task_update: TaskUpdate):
    """
    Update an existing task. Only provided fields will be updated.
    - **title**: New task title (optional)
    - **description**: New task description (optional)
    - **status**: New task status (optional)
    - **priority**: New task priority (optional)
    """
    if task_id not in tasks_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found"
        )
    
    existing_task = tasks_db[task_id]
    
    # Update only provided fields
    update_data = task_update.model_dump(exclude_unset=True)
    
    updated_task = Task(
        id=existing_task.id,
        title=update_data.get("title", existing_task.title),
        description=update_data.get("description", existing_task.description),
        status=update_data.get("status", existing_task.status),
        priority=update_data.get("priority", existing_task.priority),
        created_at=existing_task.created_at,
        updated_at=get_timestamp()
    )
    
    tasks_db[task_id] = updated_task
    
    return updated_task

# DELETE - Remove a task
@app.delete(
    "/tasks/{task_id}",
    status_code=status.HTTP_200_OK,
    tags=["Tasks"],
    summary="Delete a task"
)
async def delete_task(task_id: int):
    """
    Delete a task by its ID.
    Returns 404 if task doesn't exist.
    """
    if task_id not in tasks_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found"
        )
    
    deleted_task = tasks_db[task_id]
    del tasks_db[task_id]
    
    return {
        "message": f"Task '{deleted_task.title}' deleted successfully",
        "deleted_task": deleted_task
    }

# Health check endpoint
@app.get("/health", tags=["Health"])
async def health_check():
    """Check if the API is running"""
    return {
        "status": "healthy",
        "timestamp": get_timestamp(),
        "total_tasks": len(tasks_db)
    }