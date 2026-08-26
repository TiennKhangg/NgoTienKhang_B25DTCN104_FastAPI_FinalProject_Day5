from sqlalchemy.orm import Session
from fastapi import HTTPException
from models.club import Club, ClubMember,ClubActivity
from models.user import User
from schemas.club import ClubUpdate, ClubMemberAdd, ClubCreate

def check_club_permission(db: Session, club_id: int, current_user: User, required_role: str = None):
    is_admin = current_user.role == "ADMIN"
    if is_admin:
        return True
    member = db.query(ClubMember).filter(
        ClubMember.club_id == club_id, 
        ClubMember.user_id == current_user.id
    ).first()
    if not member:
        raise HTTPException(status_code=403, detail="Bạn không có quyền truy cập CLB này")
    if required_role and member.role != required_role:
        raise HTTPException(status_code=403, detail=f"Chỉ ADMIN hoặc {required_role} mới được thực hiện")
    return member

def create_club(db: Session, club_in: ClubCreate, current_user: User):
    new_club = Club( name=club_in.name, description=club_in.description)
    db.add(new_club)
    db.commit()
    db.refresh(new_club)
    owner = ClubMember(club_id=new_club.id, user_id=current_user.id, role="OWNER")
    db.add(owner)
    db.commit()        
    return new_club  

def get_my_clubs(db: Session, current_user: User, search: str = None):
    is_admin = current_user.role == "ADMIN"
    if is_admin:
        query = db.query(Club)
    else:
        query = db.query(Club).join(ClubMember).filter(ClubMember.user_id == current_user.id)
    if search:
        query = query.filter(Club.name.ilike(f"%{search}%"))
    return query.all()  

def get_club_pro_max(db: Session, activity_id: int, current_user: User):
    activity = db.query(ClubActivity).filter(ClubActivity.id == activity_id).first()
    if not activity:
        raise HTTPException(status_code=404, detail="Không tìm thấy hoạt động câu lạc bộ")
    check_club_permission(db, club_id=activity.club_id, current_user=current_user)
    return activity

def update_club(db: Session, club_id: int, club_in: ClubUpdate, current_user: User):
    check_club_permission(db, club_id, current_user, required_role="OWNER")
    club = db.query(Club).filter(Club.id == club_id).first()
    if not club:
        raise HTTPException(status_code=404, detail="Không tìm thấy CLB")
    if club_in.name is not None:
        club.name = club_in.name
    if club_in.description is not None:
        club.description = club_in.description
    db.commit()
    db.refresh(club)
    return club  

def delete_club(db: Session, club_id: int, current_user: User):
    check_club_permission(db, club_id, current_user, required_role="OWNER")
    club = db.query(Club).filter(Club.id == club_id).first()
    if club:
        db.delete(club)
        db.commit()  

def add_member(db: Session, club_id: int, member_in: ClubMemberAdd, current_user: User):
    check_club_permission(db, club_id, current_user, required_role="OWNER")
    target_user = db.query(User).filter(User.id == member_in.user_id).first()
    if not target_user:
        raise HTTPException(status_code=404, detail="User không tồn tại")
    existing_member = db.query(ClubMember).filter(ClubMember.club_id == club_id, ClubMember.user_id == member_in.user_id ).first()
    if existing_member:
        raise HTTPException(status_code=400, detail="User đã là thành viên")
    new_member = ClubMember(club_id=club_id, user_id=member_in.user_id, role=member_in.role)
    db.add(new_member)
    db.commit()
    db.refresh(new_member)
    return new_member

def get_club_members(db: Session, club_id: int, current_user: User):
    check_club_permission(db, club_id, current_user)
    return db.query(ClubMember).filter(ClubMember.club_id == club_id).all()  

def remove_member(db: Session, club_id: int, user_id: int, current_user: User):
    check_club_permission(db, club_id, current_user, required_role="OWNER")
    target_member = db.query(ClubMember).filter(ClubMember.club_id == club_id, ClubMember.user_id == user_id).first()
    if not target_member:
        raise HTTPException(status_code=404, detail="Thành viên không tồn tại")
    is_owner = target_member.role == "OWNER"
    if is_owner:
        owner_count = db.query(ClubMember).filter(
            ClubMember.club_id == club_id, 
            ClubMember.role == "OWNER"
        ).count()
        if owner_count <= 1:
            raise HTTPException(status_code=400, detail="Không thể xóa OWNER duy nhất")
    db.delete(target_member)
    db.commit() 