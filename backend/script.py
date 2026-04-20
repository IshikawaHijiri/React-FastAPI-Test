# scripts/insert_note.py
from app.db import SessionLocal
from app.models import Note


def main() -> None:
    db = SessionLocal()
    try:
        note = Note(
            title="sample text 2.",
            body="sample text 2. sample text 2. sample text 2. sample text 2.",
        )
        db.add(note)
        db.commit()
        db.refresh(note)

        print("inserted:")
        print(f"id={note.id}, title={note.title}, body={note.body}")
    finally:
        db.close()


if __name__ == "__main__":
    main()