from fastapi import Depends, FastAPI
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import SessionLocal
from app.models import Note
from app.schemas import NoteListItem, NoteRead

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



@app.get("/notes", response_model=list[NoteListItem])
def list_notes(db: Session = Depends(get_db)):
    notes = db.execute(select(Note)).scalars().all()

    # Alchemy Note -> NoteRead は明示変換
    note_reads = [NoteRead.model_validate(note) for note in notes]

    # NoteRead -> NoteListItem は FastAPI + Pydantic に任せる
    return note_reads