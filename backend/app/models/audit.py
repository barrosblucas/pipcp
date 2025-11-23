from typing import Optional, Dict, Any
from datetime import datetime
from beanie import Document, PydanticObjectId
from pydantic import Field

class LogAcao(Document):
    process_id: Optional[PydanticObjectId] = None
    user_id: Optional[PydanticObjectId] = None
    action: str
    details: Optional[Dict[str, Any]] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "logs_acao"
