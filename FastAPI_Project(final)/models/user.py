from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from db.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(100), unique=True, index=True)
    hashed_password = Column(String(255))
    full_name = Column(String(100))
    role = Column(String(20), default="USER") 
    is_active = Column(Boolean, default=True)
    
    clubs_owned = relationship("Club", back_populates="owner")
    club_memberships = relationship("ClubMember", back_populates="user")
    assigned_activities = relationship("ClubActivity", back_populates="assignee")