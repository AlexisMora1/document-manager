from pydantic import BaseModel
from datetime import datetime


class ReadDocumentResponse(BaseModel):
    file_name: str
    document_id: str
    preview_url: str
    created_at: datetime


class UploadDocumentRequest(BaseModel):
    file_name: str
    content: str
    username: str


class UploadDocumentResponse(BaseModel):
    message: str
    pages: int
    document_id: str


class DeleteDocumentRequest(BaseModel):
    document_id: str


class DeleteDocumentResponse(BaseModel):
    message: str
