from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from db.database import get_db
from models.user import User
from schemas.user import UserResponse
from dependencies.auth import get_current_user, RoleCheck  
from services.user import get_all_users as service_get_all_users  

router = APIRouter(prefix="/users", tags=["Users"])  

@router.get("/me", response_model=UserResponse, summary="Lấy thông tin cá nhân (Profile)", description="Trả về thông tin chi tiết của người dùng hiện tại đang đăng nhập dựa trên Access Token.")
def get_my_profile(current_user: User = Depends(get_current_user)):    
    return current_user  

@router.get("/", response_model=list[UserResponse], dependencies=[Depends(RoleCheck(["ADMIN"]))], summary="Danh sách người dùng (Chỉ Admin)",description="Trả về danh sách toàn bộ người dùng trong hệ thống .")
def get_users(search: Optional[str] = Query(None, description="Tìm kiếm theo tên hoặc email"),is_active: Optional[bool] = Query(None, description="Lọc theo trạng thái hoạt động (true/false)"), db: Session = Depends(get_db), ):   
    users = service_get_all_users(db, search=search, is_active=is_active)    
    return users