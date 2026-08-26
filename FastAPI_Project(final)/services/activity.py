from sqlalchemy.orm import Session
from fastapi import HTTPException
from models.club import ClubMember, ClubActivity
from models.user import User
from schemas.activity import ActivityCreate, ActivityUpdate
from sqlalchemy import desc, asc  

def is_admin(user: User) -> bool:
    return user.role == "ADMIN"

def check_is_member(db: Session, club_id: int, user_id: int):
    member = db.query(ClubMember).filter(ClubMember.club_id == club_id, ClubMember.user_id == user_id).first()
    if not member:
        raise HTTPException(status_code=403, detail="User không phải thành viên CLB này")
    return member  

def verify_club_access(db: Session, club_id: int, current_user: User):
    if not is_admin(current_user):
        check_is_member(db, club_id, current_user.id)

def create_activity(db: Session, club_id: int, act_in: ActivityCreate, current_user: User):
    verify_club_access(db, club_id, current_user)
    if act_in.assignee_id:
        check_is_member(db, club_id, act_in.assignee_id)
    new_act = ClubActivity(
        club_id=club_id,
        title=act_in.title,
        description=act_in.description,
        due_date=act_in.due_date,
        priority=act_in.priority,
        status=act_in.status,
        assignee_id=act_in.assignee_id
    )
    db.add(new_act)
    db.commit()
    db.refresh(new_act)
    return new_act  

def get_activities(db: Session, club_id: int, current_user: User, status: str = None, priority: str = None, search: str = None, page: int = 1, size: int = 3, sort_by: str = "created_at", order: str = "desc"):
    verify_club_access(db, club_id, current_user)
    query = db.query(ClubActivity).filter(ClubActivity.club_id == club_id)
    if status:
        query = query.filter(ClubActivity.status == status)
    if priority:
        query = query.filter(ClubActivity.priority == priority)
    if search:
        query = query.filter(ClubActivity.title.ilike(f"%{search}%"))
    total_items = query.count()
    sort_column = getattr(ClubActivity, sort_by, ClubActivity.created_at)
    if order == "asc":
        query = query.order_by(asc(sort_column))
    else:
        query = query.order_by(desc(sort_column))
    offset = (page - 1) * size
    items = query.offset(offset).limit(size).all()
    total_pages = (total_items + size - 1) // size if total_items > 0 else 0
    return {
        "total": total_items,
        "page": page,
        "size": size,
        "pages": total_pages,
        "items": items
    }  
    
def get_club_pro_max(db: Session, activity_id: int, current_user: User):
    activity = db.query(ClubActivity).filter(ClubActivity.id == activity_id).first()
    if not activity:
        raise HTTPException(status_code=404, detail="Không tìm thấy hoạt động câu lạc bộ")
    verify_club_access(db, club_id=activity.club_id, current_user=current_user)
    return activity 

def update_activity(db: Session, club_id: int, activity_id: int, act_in: ActivityUpdate, current_user: User):
    act = db.query(ClubActivity).filter(
        ClubActivity.id == activity_id,
        ClubActivity.club_id == club_id
    ).first()
    if not act:
        raise HTTPException(status_code=404, detail="Không tìm thấy hoạt động hoặc hoạt động không thuộc CLB này")
    verify_club_access(db, club_id, current_user)
    if act_in.assignee_id is not None:
        check_is_member(db, club_id, act_in.assignee_id)
    update_data = act_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(act, key, value)
    db.commit() 
    db.refresh(act)
    return act

def delete_activity(db: Session, club_id: int, activity_id: int, current_user: User):
    act = db.query(ClubActivity).filter(
        ClubActivity.id == activity_id,
        ClubActivity.club_id == club_id
    ).first()
    if not act:
        raise HTTPException(status_code=404, detail="Không tìm thấy hoạt động hoặc hoạt động không thuộc CLB này")
    verify_club_access(db, club_id, current_user)
    db.delete(act)
    db.commit()
    return {"detail": "Xóa hoạt động thành công"} 
