from typing import Optional
from datetime import datetime
from beanie import Document
from pydantic import Field

class Secretaria(Document):
    name: str
    acronym: str
    description: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "secretarias"
