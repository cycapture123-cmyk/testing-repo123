from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

app = FastAPI(title="Todo API", version="1.0.0")

# Data model
class TodoItem(BaseModel):
    id: Optional[int] = None
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: Optional[datetime] = None

# In-memory storage
todos: List[TodoItem] = []
next_id = 1

# Routes
@app.get("/")
def read_root():
    """Welcome endpoint"""
    return {"message": "Welcome to Todo API", "version": "1.0.0"}

@app.get("/todos", response_model=List[TodoItem])
def get_todos(completed: Optional[bool] = None):
    """Get all todos, optionally filtered by completion status"""
    if completed is None:
        return todos
    return [todo for todo in todos if todo.completed == completed]

@app.get("/todos/{todo_id}", response_model=TodoItem)
def get_todo(todo_id: int):
    """Get a specific todo by ID"""
    for todo in todos:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

@app.post("/todos", response_model=TodoItem)
def create_todo(item: TodoItem):
    """Create a new todo"""
    global next_id
    item.id = next_id
    item.created_at = datetime.now()
    todos.append(item)
    next_id += 1
    return item

@app.put("/todos/{todo_id}", response_model=TodoItem)
def update_todo(todo_id: int, item: TodoItem):
    """Update an existing todo"""
    for i, todo in enumerate(todos):
        if todo.id == todo_id:
            item.id = todo_id
            item.created_at = todo.created_at
            todos[i] = item
            return item
    raise HTTPException(status_code=404, detail="Todo not found")

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    """Delete a todo"""
    for i, todo in enumerate(todos):
        if todo.id == todo_id:
            deleted = todos.pop(i)
            return {"message": "Todo deleted", "todo": deleted}
    raise HTTPException(status_code=404, detail="Todo not found")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
