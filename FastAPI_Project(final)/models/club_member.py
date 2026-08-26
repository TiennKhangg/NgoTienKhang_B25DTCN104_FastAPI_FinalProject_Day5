from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from db.database import Base

class ClubMember(Base):
    __tablename__ = "club_members"
    id = Column(Integer, primary_key=True, index=True)
    club_id = Column(Integer, ForeignKey("clubs.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    role = Column(String(20), default="MEMBER") 
    joined_at = Column(DateTime,default=lambda: datetime.now(timezone.utc))   
    club = relationship("Club", back_populates="members")
    user = relationship("User", back_populates="club_memberships")