from fastapi import FastAPI, Query
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Task Summary API", version="1.0.0")


class Task(BaseModel):
    """Task model for API requests"""
    id: int
    title: str
    description: str
    creator: str
    type: str
    completed: bool = False


class PaginatedResponse(BaseModel):
    """Paginated response model"""
    items: List[Task]
    total: int
    skip: int
    limit: int
    page: int
    total_pages: int


# Sample data
TASKS_DB = [
    {"id": 1, "title": "Create FastAPI server", "description": "Set up basic FastAPI", "creator": "alice", "type": "backend", "completed": True},
    {"id": 2, "title": "Add endpoints", "description": "Add REST endpoints", "creator": "bob", "type": "backend", "completed": False},
    {"id": 3, "title": "Design UI", "description": "Create UI mockups", "creator": "alice", "type": "frontend", "completed": True},
    {"id": 4, "title": "Database setup", "description": "Configure database", "creator": "charlie", "type": "devops", "completed": False},
    {"id": 5, "title": "API documentation", "description": "Write API docs", "creator": "bob", "type": "documentation", "completed": True},
    {"id": 6, "title": "Unit tests", "description": "Write unit tests", "creator": "alice", "type": "testing", "completed": False},
    {"id": 7, "title": "Authentication", "description": "Implement auth", "creator": "charlie", "type": "backend", "completed": True},
    {"id": 8, "title": "Deployment", "description": "Deploy to production", "creator": "bob", "type": "devops", "completed": False},
]


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Task Summary API",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.get("/tasks", response_model=PaginatedResponse)
async def get_tasks(
    skip: int = Query(0, ge=0, description="Number of tasks to skip"),
    limit: int = Query(10, ge=1, le=100, description="Number of tasks to return"),
    creator: Optional[str] = Query(None, description="Filter by task creator"),
    type: Optional[str] = Query(None, description="Filter by task type")
):
    """Get tasks with filtering and pagination"""
    
    # Filter tasks
    filtered_tasks = TASKS_DB
    
    if creator:
        filtered_tasks = [t for t in filtered_tasks if t["creator"].lower() == creator.lower()]
    
    if type:
        filtered_tasks = [t for t in filtered_tasks if t["type"].lower() == type.lower()]
    
    # Calculate pagination
    total = len(filtered_tasks)
    total_pages = (total + limit - 1) // limit
    page = (skip // limit) + 1
    
    # Apply pagination
    paginated_tasks = filtered_tasks[skip:skip + limit]
    
    return PaginatedResponse(
        items=paginated_tasks,
        total=total,
        skip=skip,
        limit=limit,
        page=page,
        total_pages=total_pages
    )


@app.post("/tasks", response_model=Task)
async def create_task(task: Task):
    """Create a new task"""
    new_id = max([t["id"] for t in TASKS_DB]) + 1
    new_task = {
        "id": new_id,
        "title": task.title,
        "description": task.description,
        "creator": task.creator,
        "type": task.type,
        "completed": task.completed
    }
    TASKS_DB.append(new_task)
    return new_task


@app.get("/tasks/{task_id}", response_model=Task)
async def get_task(task_id: int):
    """Get a specific task by ID"""
    for task in TASKS_DB:
        if task["id"] == task_id:
            return task
    return {"error": "Task not found"}


@app.put("/tasks/{task_id}")
async def update_task(task_id: int, task: Task):
    """Update a task""", response_model=Task)
async def update_task(task_id: int, task: Task):
    """Update a task"""
    for i, t in enumerate(TASKS_DB):
        if t["id"] == task_id:
            updated_task = {
                "id": task_id,
                "title": task.title,
                "description": task.description,
                "creator": task.creator,
                "type": task.type,
                "completed": task.completed
            }
            TASKS_DB[i] = updated_task
            return updated_task
    return {"error": "Task not found"
@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int):
    """Delete a task"""
    for i, task in enumerate(TASKS_DB):
        if task["id"] == task_id:
            TASKS_DB.pop(i)
            return {"message": f"Task {task_id} deleted successfully"}
    return {"error": "Task not found"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
