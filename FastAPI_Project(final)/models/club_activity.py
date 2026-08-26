from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from db.database import Base

class ClubActivity(Base):
    __tablename__ = "club_activities"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200))
    description = Column(Text, nullable=True)
    club_id = Column(Integer, ForeignKey("clubs.id"))
    assignee_id = Column(Integer, ForeignKey("users.id"), nullable=True) 
    status = Column(String(20), default="TODO")       
    priority = Column(String(20), default="MEDIUM")   
    due_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime,default=lambda: datetime.now(timezone.utc))   
    club = relationship("Club", back_populates="activities")
    assignee = relationship("User", back_populates="assigned_activities")