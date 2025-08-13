from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# 基础待办事项模式
class TodoBase(BaseModel):
    title: str

# 创建待办事项模式
class TodoCreate(TodoBase):
    pass

# 更新待办事项模式
class TodoUpdate(BaseModel):
    title: Optional[str] = None
    completed: Optional[bool] = None

# 待办事项响应模式
class TodoResponse(TodoBase):
    id: int
    completed: bool
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }

# 待办事项列表响应模式
class TodoListResponse(BaseModel):
    success: bool
    data: List[TodoResponse]
    total: int

# 单个待办事项响应模式
class TodoSingleResponse(BaseModel):
    success: bool
    data: TodoResponse

# 消息响应模式
class MessageResponse(BaseModel):
    success: bool
    message: str
