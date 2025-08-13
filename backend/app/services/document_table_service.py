from app.config.table_config import SessionDep
from app.models.document_model import Document, DocumentUpload
from app.utils.logger_utils import get_logger
from fastapi import HTTPException
from sqlmodel import select, desc, delete
import fitz
import os

STORAGE_PATH = os.getenv("STORAGE_PATH")

logger = get_logger(__name__)


class DocumentTableService:

    @staticmethod
    async def read_documents(username: str, session: SessionDep):
        statement = select(Document).where(Document.username == username).order_by(desc(Document.created_at))

        documents = session.exec(statement).all()

        return documents

    @staticmethod
    async def upload_document(document: DocumentUpload, session: SessionDep):
        db_document = Document.model_validate(document)
        session.add(db_document)
        session.commit()
        session.refresh(db_document)

    @staticmethod
    async def delete_document(document_id:str, session: SessionDep):
        select_statement = select(Document).where(Document.document_id == document_id)

        document = session.exec(statement=select_statement).first()
        if not document:
            raise HTTPException(status_code=404, detail="Document not found")

        statement = delete(Document).where(Document.document_id == document_id)

        session.exec(statement=statement)
        session.commit()

        return document.storage_path, document.username

