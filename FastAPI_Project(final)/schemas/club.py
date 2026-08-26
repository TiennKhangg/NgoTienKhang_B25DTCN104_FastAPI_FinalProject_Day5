from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

class ClubBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=1000)

class ClubCreate(ClubBase):
    pass

class ClubUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=1000)

class ClubResponse(ClubBase):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

class ClubMemberAdd(BaseModel):
    user_id: int
    role: str = Field(default="MEMBER", description="Role trong CLB: OWNER, ADMIN, MEMBER")

class ClubMemberResponse(BaseModel):
    id: int
    club_id: int
    user_id: int
    role: str
    joined_at: datetime
    
    class Config:
        from_attributes = True

class LogResponse(BaseModel):
    id: int
    club_id: int | None
    user_id: int
    action: str
    detail: str | None
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
