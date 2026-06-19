from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from models.user import User
from schemas.user import UserCreate, UserResponse

router = APIRouter(prefix="/api/users", tags=["Users"])

@router.post("/register", response_model=UserResponse, status_code=201)
def register_user(user_in: UserCreate, request: Request, db: Session = Depends(get_db)):
    # 중복 ID 검증
    db_user = db.query(User).filter(User.username == user_in.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="이미 존재하는 학번/ID입니다.")

    # main.py의 lifespan에서 미리 전역 로드해 둔 ML 모델 가져오기
    classifier = request.app.state.classifier
    best_label, best_score = classifier.predict_position(user_in.bio)

    # 데이터베이스 저장
    new_user = User(
        username=user_in.username,
        name=user_in.name,
        bio=user_in.bio,
        predicted_position=best_label,
        confidence=best_score
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/", response_model=List[UserResponse])
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()