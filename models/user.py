from sqlalchemy import Column, Integer, String, Text, Float
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(20), unique=True, nullable=False)
    name = Column(String(50), nullable=False)
    bio = Column(Text, nullable=False)
    predicted_position = Column(String(30), nullable=True)  # ML 분류 결과
    confidence = Column(Float, nullable=True)              # ML 분류 신뢰도

    posts = relationship("TeamPost", back_populates="leader", cascade="all, delete-orphan")