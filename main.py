from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Task Summary API", version="1.0.0")


class Task(BaseModel):
    """Task model for API requests"""
    title: str
    description: str
    completed: bool = False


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


@app.get("/tasks")
async def get_tasks():
    """Get all tasks"""
    return {
        "tasks": [
            {"id": 1, "title": "Create FastAPI server", "completed": True},
            {"id": 2, "title": "Add endpoints", "completed": False}
        ]
    }


@app.post("/tasks")
async def create_task(task: Task):
    """Create a new task"""
    return {
        "id": 1,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
        "message": "Task created successfully"
    }


@app.get("/tasks/{task_id}")
async def get_task(task_id: int):
    """Get a specific task by ID"""
    return {
        "id": task_id,
        "title": "Sample Task",
        "description": "This is a sample task",
        "completed": False
    }


@app.put("/tasks/{task_id}")
async def update_task(task_id: int, task: Task):
    """Update a task"""
    return {
        "id": task_id,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
        "message": "Task updated successfully"
    }


@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int):
    """Delete a task"""
    return {
        "id": task_id,
        "message": "Task deleted successfully"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
