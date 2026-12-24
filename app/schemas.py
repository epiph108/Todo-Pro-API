from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from app.models import UserRole
from app.models import TodoPriority, TodoStatus, UserRole
class UserRegister(BaseModel):
    name: str = Field(..., min_length=2, max_length=100, examples=["Asha"])
    email: EmailStr = Field(..., examples=["asha@example.com"])
    password: str = Field(..., min_length=6, max_length=128, examples=["secret123"])

class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    email: EmailStr
    role: UserRole
    created_at: datetime

class UserLogin(BaseModel):
    email: EmailStr = Field(..., examples=["asha@example.com"])
    password: str = Field(..., examples=["secret123"])

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"

class RoleUpdate(BaseModel):
    role: UserRole

class AttachmentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    todo_id: int
    original_filename: str
    content_type: str
    file_size: int
    uploaded_at: datetime


class TodoCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, examples=["Study FastAPI"])
    description: str | None = Field(None, examples=["Finish schemas"])
    status: TodoStatus = TodoStatus.PENDING
    priority: TodoPriority = TodoPriority.MEDIUM
    tag: str | None = Field(None, max_length=50, examples=["study"])
    due_date: datetime | None = None


class TodoUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=200)
    description: str | None = None
    status: TodoStatus | None = None
    priority: TodoPriority | None = None
    tag: str | None = Field(None, max_length=50)
    due_date: datetime | None = None
class TodoOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str | None
    status: TodoStatus
    priority: TodoPriority
    tag: str | None
    due_date: datetime | None
    owner_id: int
    created_at: datetime
    updated_at: datetime
    attachments: list[AttachmentOut] = []
class PaginatedTodos(BaseModel):
    items: list[TodoOut]
    total: int
    page: int
    page_size: int
    total_pages: int
class ErrorResponse(BaseModel):
    success: bool = False
    error: str
    detail: str | list
    request_id: str