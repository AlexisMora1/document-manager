from fastapi import APIRouter, UploadFile, Form, File
from app.schemas.document_schema import (
    UploadDocumentRequest,
    UploadDocumentResponse,
    DeleteDocumentRequest,
    DeleteDocumentResponse,
)
from app.controllers.document_controller import (
    handle_upload,
    handle_delete,
    handle_read,
    handle_preview
)
from app.config.table_config import SessionDep


router = APIRouter()


@router.get("/documents")
async def read_documents(username: str, session: SessionDep):
    return await handle_read(username, session)


@router.get("/document/{username}/{document_id}/preview")
async def get_preview(username: str, document_id:str):
    return await handle_preview(username, document_id)


@router.post("/document", response_model=UploadDocumentResponse)
async def upload_document(request: UploadDocumentRequest, session: SessionDep):
    return await handle_upload(request, session)


@router.delete("/document/delete/{document_id}", response_model=DeleteDocumentResponse)
async def delete_document(document_id: str, session: SessionDep):
    return await handle_delete(document_id, session)
