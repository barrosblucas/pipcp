from typing import Optional
from datetime import datetime
from enum import Enum
from beanie import Document, Indexed, PydanticObjectId
from pydantic import Field
import pymongo

class DocumentType(str, Enum):
    HISTORICO = "HISTORICO"
    ANEXO = "ANEXO"
    OUTRO = "OUTRO"

class DocumentFile(Document):
    process_id: Optional[PydanticObjectId] = None
    filename: str
    file_path: str
    mime_type: str
    doc_type: DocumentType = DocumentType.HISTORICO
    has_ocr: bool = False
    extracted_text: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "document_files"
        indexes = [
            [
                ("extracted_text", pymongo.TEXT),
                ("filename", pymongo.TEXT),
            ],
        ]
