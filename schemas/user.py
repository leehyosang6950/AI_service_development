from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    username: str
    name: str
    bio: str

class UserResponse(BaseModel):
    id: int
    username: str
    name: str
    bio: str
    predicted_position: Optional[str] = None
    confidence: Optional[float] = None

    class Config:
        from_attributes = True