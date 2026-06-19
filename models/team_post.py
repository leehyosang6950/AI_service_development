from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class TeamPost(Base):
    __tablename__ = "team_posts"

    id = Column(Integer, primary_key=True, index=True)
    leader_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    team_name = Column(String(50), nullable=False)
    idea = Column(Text, nullable=False)
    required_position = Column(String(30), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    leader = relationship("User", back_populates="posts")