from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List  
from db.database import get_db
from models.user import User
from schemas.club import ClubCreate, ClubUpdate, ClubResponse, ClubMemberAdd, ClubMemberResponse
import services.club_service as club_service 
from dependencies.auth import get_current_user  

router = APIRouter(prefix="/clubs", tags=["Clubs"])  

@router.post("", response_model=ClubResponse, status_code=status.HTTP_201_CREATED,
    summary="Tạo câu lạc bộ mới",
    description="Người dùng đăng nhập có thể tạo câu lạc bộ mới.")
def create_club(club_in: ClubCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return club_service.create_club(db, club_in, current_user)  

@router.get("", response_model=List[ClubResponse],
    summary="Danh sách câu lạc bộ của tôi",
    description="Trả về danh sách các câu lạc bộ mà người dùng hiện tại đang tham gia.")
def get_my_clubs(search: str = None, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return club_service.get_my_clubs(db, current_user, search)  

@router.patch( "/{id}", response_model=ClubResponse,
    summary="Cập nhật thông tin câu lạc bộ",
    description="Cập nhật các thông tin của câu lạc bộ (như tên, mô tả).")
def update_club(id: int, club_in: ClubUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return club_service.update_club(db, id, club_in, current_user)  

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT,summary="Xóa câu lạc bộ", description="Xóa hoàn toàn câu lạc bộ khỏi hệ thống.")
def delete_club(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    club_service.delete_club(db, id, current_user)
    return {"detail": "Đã xóa thành công"}  

@router.post( "/{id}/members", response_model=ClubMemberResponse, status_code=status.HTTP_201_CREATED,  summary="Thêm thành viên vào câu lạc bộ", description="Thêm một user khác vào câu lạc bộ và gán role. ")
def add_member(id: int, member_in: ClubMemberAdd, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return club_service.add_member(db, id, member_in, current_user)  

@router.get("/{id}/members", response_model=List[ClubMemberResponse], summary="Danh sách thành viên câu lạc bộ", description="Trả về danh sách toàn bộ thành viên và role tương ứng của họ trong câu lạc bộ.")
def get_club_members(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return club_service.get_club_members(db, id, current_user)  

@router.delete("/{id}/members/{user_id}", status_code=status.HTTP_204_NO_CONTENT,
    summary="Xóa thành viên khỏi câu lạc bộ",
    description="Xóa một thành viên (dựa theo user_id) khỏi câu lạc bộ. ")
def remove_member(id: int, user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    club_service.remove_member(db, id, user_id, current_user)
    return {"detail": "Đã xóa thành viên"}