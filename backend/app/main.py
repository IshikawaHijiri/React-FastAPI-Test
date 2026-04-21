from fastapi import Depends, FastAPI, HTTPException, Response, status
from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import settings
from app.db import SessionLocal
from app.models import Note
from app.schemas import NoteListItem, NoteRead
from app.dependencies import get_current_user, get_db
from app.models import User
from app.schemas import UserCreate, UserLogin, UserRead
from app.security import create_access_token, hash_password, verify_password


app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/health")
def health():
    return {"status": "ok"}


"""
@app.get("/notes")
def list_notes(db: Session = Depends(get_db)):
    notes = db.execute(select(Note)).scalars().all()

    return [
        {
            "id": note.id,
            "title": note.title,
            "body": note.body,
        }
        for note in notes
    ]#"""



@app.get("/api/notes", response_model=list[NoteListItem])
def list_notes(db: Session = Depends(get_db)):
    notes = db.execute(select(Note)).scalars().all()

    # Alchemy Note -> NoteRead は明示変換
    note_reads = [NoteRead.model_validate(note) for note in notes]

    # NoteRead -> NoteListItem は FastAPI + Pydantic に任せる
    return note_reads



# 認証関係
# 後でフロント直叩きも試せるように入れておく
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def set_auth_cookie(response: Response, token: str) -> None:
    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        secure=settings.cookie_secure,
        samesite=settings.cookie_samesite,
        domain=settings.cookie_domain,
        max_age=settings.access_token_expire_minutes * 60,
        path="/",
    )


def clear_auth_cookie(response: Response) -> None:
    response.delete_cookie(
        key="access_token",
        httponly=True,
        secure=settings.cookie_secure,
        samesite=settings.cookie_samesite,
        domain=settings.cookie_domain,
        path="/",
    )


@app.post("/api/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.username == user_in.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="Username already exists")

    user = User(
        username=user_in.username,
        password_hash=hash_password(user_in.password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@app.post("/api/login")
def login(user_in: UserLogin, response: Response, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == user_in.username).first()
    if user is None or not verify_password(user_in.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    token = create_access_token(user.id, user.username)
    set_auth_cookie(response, token)

    return {"message": "Logged in"}


@app.post("/api/logout")
def logout(response: Response):
    clear_auth_cookie(response)
    return {"message": "Logged out"}


@app.get("/api/me", response_model=UserRead)
def me(current_user: User = Depends(get_current_user)):
    return current_user