from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import engine, Base
from routers import user, team_post
from ml.predictor import PositionClassifier

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🤖 AI 포지션 분류 모델 로드 시작...")
    app.state.classifier = PositionClassifier()
    print("✅ AI 모델 로드 완료. 서비스 제공 가능.")
    yield
    print("🛑 서버 종료 및 리소스 반환.")

# 데이터베이스 테이블 생성
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Hackaton-Match AI Server",
    description="수행평가 제출용 FastAPI + SQLAlchemy ORM + HF ML 인공지능 연동 서버",
    version="1.0.0",
    lifespan=lifespan
)

# 분리해 둔 기능별 API 라우터들을 메인 앱에 등록
app.include_router(user.router)
app.include_router(team_post.router)