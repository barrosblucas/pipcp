from typing import Any, List
from fastapi import APIRouter, Depends, File, UploadFile, HTTPException
from app.models.document import DocumentFile, DocumentType
from app.models.user import User
from app.api import deps
import shutil
import os

router = APIRouter()

@router.post("/upload", response_model=DocumentFile)
async def upload_document(
    file: UploadFile = File(...),
    doc_type: DocumentType = DocumentType.HISTORICO,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    # Ensure upload directory exists
    upload_dir = "uploads"
    os.makedirs(upload_dir, exist_ok=True)
    
    file_location = f"{upload_dir}/{file.filename}"
    with open(file_location, "wb+") as file_object:
        shutil.copyfileobj(file.file, file_object)
        
    doc = DocumentFile(
        filename=file.filename,
        file_path=file_location,
        mime_type=file.content_type,
        doc_type=doc_type
    )
    
    # Extract text immediately (for MVP) - In production, use a background task (Celery/Arq)
    from app.services.ocr import extract_text_from_file
    extracted_text = extract_text_from_file(file_location, file.content_type)
    
    if extracted_text:
        doc.extracted_text = extracted_text
        doc.has_ocr = True
        
    await doc.create()
    
    return doc

@router.get("/{doc_id}", response_model=DocumentFile)
async def read_document(
    doc_id: str,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    doc = await DocumentFile.get(doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return doc

@router.get("/", response_model=List[DocumentFile])
async def list_documents(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    docs = await DocumentFile.find_all().sort(-DocumentFile.created_at).skip(skip).limit(limit).to_list()
    return docs
