from typing import Optional, Dict, Any
from datetime import datetime
from enum import Enum
from beanie import Document, PydanticObjectId
from pydantic import Field

class PlanningDocType(str, Enum):
    DFD = "DFD"
    ETP = "ETP"
    TR = "TR"

class PlanningDocStatus(str, Enum):
    RASCUNHO = "RASCUNHO"
    EM_REVISAO = "EM_REVISAO"
    FINAL = "FINAL"

class DocumentoPlanejamento(Document):
    type: PlanningDocType
    process_id: PydanticObjectId
    version: int = 1
    status: PlanningDocStatus = PlanningDocStatus.RASCUNHO
    content_json: Optional[Dict[str, Any]] = None
    content_html: Optional[str] = None
    original_file_id: Optional[PydanticObjectId] = None
    creator_id: Optional[PydanticObjectId] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "documentos_planejamento"
