from app.schemas.document_schema import (
    UploadDocumentRequest,
    UploadDocumentResponse,
    DeleteDocumentRequest,
    DeleteDocumentResponse,
    ReadDocumentResponse,
)
from app.utils.time_utils import get_current_time
from app.utils.exceptions_utils import exception_handler
from app.services.document_table_service import DocumentTableService
from app.services.document_storage_service import DocumentStorageService
from app.models.document_model import DocumentUpload, Document
from app.utils.logger_utils import get_logger
from app.utils.path_utils import create_storage_paths, construct_img_path
from typing import List
from fastapi import HTTPException
from fastapi.responses import FileResponse
import base64
from datetime import datetime
from uuid import uuid4
import fitz
import os

STORAGE_PATH = os.getenv("STORAGE_PATH")

logger = get_logger(__name__)


@exception_handler
async def handle_read(username: str, session) -> List[ReadDocumentResponse]:
    documents: List[Document] = await DocumentTableService.read_documents(
        username=username, session=session
    )

    response = [
        ReadDocumentResponse(
            file_name=document.file_name,
            document_id=document.document_id,
            preview_url=document.preview_url,
            created_at=document.created_at
        )
        for document in documents
    ]

    return response


@exception_handler
async def handle_preview(
    username: str,
    document_id: str
):
    img_path = construct_img_path(STORAGE_PATH, username, document_id)

    if not os.path.exists(img_path):
        raise HTTPException(status_code=404, detail="Preview not found")  

    return FileResponse(img_path, media_type="image/png")



@exception_handler
async def handle_upload(
    request: UploadDocumentRequest, session
) -> UploadDocumentResponse:
    file_name = request.file_name
    username = request.username
    pdf_bytes = base64.b64decode(request.content)
    current_time = get_current_time()
    document_id = str(uuid4())

    if not file_name.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="The file must be PDF")

    if not username:
        raise HTTPException(status_code=400, detail="Invalid user token")

    logger.info(f"Document received: {file_name} from {username} user")

    doc = fitz.open(stream=pdf_bytes, filetype="pdf")

    pdf_path, img_path = create_storage_paths(
        storage=STORAGE_PATH,
        username=username,
        document_id=document_id,
        file_name=file_name
    )

    document_upload = DocumentUpload(
        file_name=file_name,
        username=username,
        created_at=current_time,
        document_id=document_id,
        storage_path=pdf_path,
        preview_url=f"/api/document/{username}/{document_id}/preview",
        pages=doc.page_count,
    )

    await DocumentTableService.upload_document(
        document=document_upload,
        session=session,
    )

    logger.info("Document saved on the database sucesfully!")

    await DocumentStorageService.save_document(
        pdf_path=pdf_path, img_path=img_path, content=doc
    )

    logger.info("Document saved on the storage path succesfully!")

    message = "Document was loaded succesfully!"

    return UploadDocumentResponse(
        message=message, pages=doc.page_count, document_id=document_id
    )


@exception_handler
async def handle_delete(document_id:str, session) -> DeleteDocumentResponse:
    if not document_id:
        raise HTTPException(status_code=400, detail="Document id must be provided")
    
    pdf_path, username = await DocumentTableService.delete_document(
        document_id=document_id,
        session=session
    )

    img_path = construct_img_path(storage=STORAGE_PATH, username=username, document_id=document_id)

    await DocumentStorageService.remove_documents(pdf_path=pdf_path, img_path=img_path)

    logger.info("Documents deleted sucesfully!")

    return DeleteDocumentResponse(message="The document was deleted sucesfully!")


