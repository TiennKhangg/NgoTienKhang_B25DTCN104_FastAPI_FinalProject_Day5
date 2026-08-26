from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from db.database import Base
from models.club_member import ClubMember
from models.club_activity import ClubActivity
class Club(Base):
    __tablename__ = "clubs"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), index=True)
    description = Column(Text, nullable=True)
    owner_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime,default=lambda: datetime.now(timezone.utc))
    owner = relationship("User", back_populates="clubs_owned")
    members = relationship("ClubMember", back_populates="club")
    activities = relationship("ClubActivity", back_populates="club")