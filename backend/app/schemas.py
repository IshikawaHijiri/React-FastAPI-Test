from typing import Any

from pydantic import BaseModel, ConfigDict, Field, model_validator


class NoteRead(BaseModel):
    id: int
    title: str
    body: str | None

    model_config = ConfigDict(from_attributes=True)


class NoteListItem(BaseModel):
    id: int
    title: str
    body_preview: str = Field(max_length=23)

    @model_validator(mode="before")
    @classmethod
    def convert_from_note_read(cls, data: Any) -> Any:
        # FastAPIのresponse_model経由で NoteRead が来る想定
        if isinstance(data, NoteRead):
            body = data.body or ""
            body_preview = body[:20] + "..." if len(body) > 20 else body
            return {
                "id": data.id,
                "title": data.title,
                "body_preview": body_preview,
            }

        # dictで来た場合も一応対応
        if isinstance(data, dict) and "body" in data and "body_preview" not in data:
            body = data.get("body") or ""
            body_preview = body[:20] + "..." if len(body) > 20 else body
            return {
                "id": data["id"],
                "title": data["title"],
                "body_preview": body_preview,
            }

        return data
    

# 認証関係
class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=8, max_length=100)


class UserLogin(BaseModel):
    username: str
    password: str


class UserRead(BaseModel):
    id: int
    username: str

    model_config = ConfigDict(from_attributes=True)