from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Literal, List, TypeVar, Generic
from datetime import datetime

Priority = Literal["LOW", "MEDIUM", "HIGH"]
Status = Literal["TODO", "IN_PROGRESS", "DONE"]

class ActivityBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=150)
    description: Optional[str] = Field(default=None, max_length=2000)
    due_date: Optional[datetime] = None
    priority: Priority = Field(default="MEDIUM")
    status: Status = Field(default="TODO")
    assignee_id: Optional[int] = Field(default=None)

class ActivityCreate(ActivityBase):
    pass

class ActivityUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=150)
    description: Optional[str] = Field(default=None, max_length=2000)
    due_date: Optional[datetime] = None
    priority: Optional[Priority] = None
    status: Optional[Status] = Field(default = None)
    assignee_id: Optional[int] = None

class ActivityResponse(ActivityBase):
    id: int
    club_id: int
    created_at: datetime    
    model_config = ConfigDict(from_attributes=True)

T = TypeVar("T")

class PaginatedResponse(BaseModel, Generic[T]):
    total: int = Field(...)
    page: int = Field(...)
    size: int = Field(...)
    pages: int = Field(...)
    items: List[T] = Field(...)

class CommentCreate(BaseModel):
    content: str = Field(..., min_length=1, max_length=1000)

class CommentResponse(BaseModel):
    id: int
    activity_id: int
    user_id: int
    content: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class AttachmentResponse(BaseModel):
    id: int
    activity_id: int
    user_id: int
    original_name: str
    file_path: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)