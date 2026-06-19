from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from models.team_post import TeamPost
from models.user import User
from schemas.team_post import TeamPostCreate, TeamPostResponse

router = APIRouter(prefix="/api/team-posts", tags=["Team Posts"])


@router.post("/", response_model=TeamPostResponse, status_code=201)
def create_team_post(post_data: TeamPostCreate, db: Session = Depends(get_db)):
    new_post = TeamPost(
        leader_id=post_data.leader_id,
        team_name=post_data.team_name,
        idea=post_data.idea,
        required_position=post_data.required_position
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@router.get("/{post_id}")
def get_team_post_detail(post_id: int, db: Session = Depends(get_db)):
    post = db.query(TeamPost).filter(TeamPost.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="해당 팀 모집 글을 찾을 수 없습니다.")

    # AI 추천 로직: 모집하는 포지션과 유저의 AI 예측 포지션이 일치하는 유저들을 조회
    recommended_users = db.query(User).filter(
        User.predicted_position == post.required_position
    ).order_by(User.confidence.desc()).all()  # 확신도 높은 순으로 정렬

    return {
        "post_id": post.id,
        "team_name": post.team_name,
        "idea": post.idea,
        "required_position": post.required_position,
        "recommended_users": recommended_users
    }


# [5번 기능] 팀 모집 글 삭제
@router.delete("/{post_id}")
def delete_team_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(TeamPost).filter(TeamPost.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="해당 팀 모집 글을 찾을 수 없습니다.")

    db.delete(post)
    db.commit()
    return {"message": "팀 모집 글이 성공적으로 삭제되었습니다."}