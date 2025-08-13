from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException, Query
from sqlmodel import Field, Session, SQLModel, create_engine, select
from datetime import datetime


class DocumentBase(SQLModel):
    file_name: str = Field(index=True)
    created_at: datetime = Field(default=None, index=True)
    storage_path: str


class Document(DocumentBase, table=True):
    document_id: str = Field(default=None, primary_key=True)
    pages: int
    username: str
    preview_url: str


class DocumentUpload(DocumentBase):
    document_id: str
    pages: int
    username: str
    preview_url: str
