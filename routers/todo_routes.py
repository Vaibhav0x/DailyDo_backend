from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from deps import get_db, get_current_user
from models import Todo, User
from schemas import TodoCreate, TodoOut

router = APIRouter(prefix="/todos", tags=["Todos"])


@router.get("/", response_model=List[TodoOut])
def get_todos(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    todos = db.query(Todo).filter(Todo.owner_id == current_user.id).all()
    return todos


@router.post("/", response_model=TodoOut)
def create_todo(
    todo_in: TodoCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    todo = Todo(
        title=todo_in.title,
        owner_id=current_user.id,
        completed=False,
    )
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo


@router.put("/{todo_id}/toggle", response_model=TodoOut)
def toggle_todo(
    todo_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    todo = db.query(Todo).filter(
        Todo.id == todo_id, Todo.owner_id == current_user.id
    ).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    todo.completed = not todo.completed
    db.commit()
    db.refresh(todo)
    return todo
