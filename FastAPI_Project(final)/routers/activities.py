from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import Literal, Optional

from dependencies.auth import get_current_user
from db.database import get_db
from models.user import User
from schemas.activity import ActivityCreate, ActivityUpdate, ActivityResponse, PaginatedResponse
import services.activity as activity_service  
from services.activity import create_activity

router = APIRouter(tags=["Activities"])  

@router.post("/clubs/{club_id}/activities", response_model=ActivityResponse, status_code=status.HTTP_201_CREATED, summary="Tạo hoạt động mới",
    description="")
def create_activity(club_id: int, act_in: ActivityCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return activity_service.create_activity(db, club_id, act_in, current_user)  

@router.get("/clubs/{club_id}/activities", response_model=PaginatedResponse[ActivityResponse], 
    summary="Danh sách hoạt động câu lạc bộ",
    description = "")
def read_activities(
    club_id: int,
    page: int = 1, size: int = 3,
    sort_by: Literal["created_at", "due_date"] = "created_at", order: Literal["asc", "desc"] = "desc",
    status: Optional[str] = None, priority: Optional[str] = None, search: Optional[str] = None,
    db: Session = Depends(get_db), current_user: User = Depends(get_current_user)
):
    return activity_service.get_activities(db, club_id, current_user, status, priority, search, page, size, sort_by, order)

@router.get("/activities/{id}", response_model=ActivityResponse, summary="Chi tiết hoạt động câu lạc bộ",
    description ="Lấy toàn bộ hoạt động CLB")
def read_activity(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return activity_service.get_club_pro_max(db, activity_id=id, current_user=current_user)  

@router.patch("/activities/{activity_id}", response_model=ActivityResponse, summary="Cập nhật hoạt động",
    description = "Cập nhật hoạt động dựa trên ID")
def update_club_activity(activity_id: int, act_in: ActivityUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return activity_service.update_activity(db, activity_id, act_in, current_user)  

@router.delete("/clubs/{club_id}/activities/{activity_id}", summary="Xóa hoạt động",
    description= "Xóa hoạt động dựa trên ID")
def delete_club_activity(club_id: int, activity_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    activity_service.delete_activity(db, club_id, activity_id, current_user)
    return {"detail": "Đã xóa hoạt động"}
