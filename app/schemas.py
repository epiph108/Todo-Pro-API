from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from app.models import UserRole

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