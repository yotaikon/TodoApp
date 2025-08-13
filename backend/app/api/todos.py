from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
from ..database import get_db
from ..models import Todo
from ..schemas import TodoCreate, TodoUpdate, TodoResponse, TodoListResponse, TodoSingleResponse, MessageResponse

router = APIRouter(prefix="/api/todos", tags=["todos"])

@router.get("/", response_model=TodoListResponse)
def get_todos(
    status: Optional[str] = Query(None, description="筛选状态: all, completed, pending"),
    db: Session = Depends(get_db)
):
    """
    获取待办事项列表
    - status: 筛选条件 (all/completed/pending)
    """
    query = db.query(Todo)
    
    if status == "completed":
        query = query.filter(Todo.completed == True)
    elif status == "pending":
        query = query.filter(Todo.completed == False)
    # status == "all" 或 None 时返回所有
    
    todos = query.order_by(Todo.created_at.desc()).all()
    
    return TodoListResponse(
        success=True,
        data=todos,
        total=len(todos)
    )

@router.post("/", response_model=TodoSingleResponse)
def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    """
    创建新的待办事项
    """
    db_todo = Todo(title=todo.title)
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    
    return TodoSingleResponse(
        success=True,
        data=db_todo
    )

@router.put("/{todo_id}", response_model=TodoSingleResponse)
def update_todo(todo_id: int, todo_update: TodoUpdate, db: Session = Depends(get_db)):
    """
    更新待办事项
    """
    db_todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="待办事项不存在")
    
    update_data = todo_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_todo, field, value)
    
    db.commit()
    db.refresh(db_todo)
    
    return TodoSingleResponse(
        success=True,
        data=db_todo
    )
@router.delete("/completed", response_model=MessageResponse)
def delete_completed_todos(db: Session = Depends(get_db)):
    """
    批量删除已完成的待办事项
    """
    completed_todos = db.query(Todo).filter(Todo.completed == True).all()
    count = len(completed_todos)
    
    for todo in completed_todos:
        db.delete(todo)
    
    db.commit()
    
    return MessageResponse(
        success=True,
        message=f"已删除 {count} 个已完成的待办事项"
    )

@router.delete("/all", response_model=MessageResponse)
def delete_all_todos(db: Session = Depends(get_db)):
    """
    删除所有待办事项
    """
    all_todos = db.query(Todo).all()
    count = len(all_todos)
    
    for todo in all_todos:
        db.delete(todo)
    
    db.commit()
    
    return MessageResponse(
        success=True,
        message=f"已删除所有待办事项"
    ) 
@router.delete("/{todo_id}", response_model=MessageResponse)
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    """
    删除单个待办事项
    """
    db_todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="待办事项不存在")
    
    db.delete(db_todo)
    db.commit()
    
    return MessageResponse(
        success=True,
        message="待办事项已删除"
    )

