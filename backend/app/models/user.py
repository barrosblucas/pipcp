from typing import Optional
from enum import Enum
from datetime import datetime
from beanie import Document, Indexed, PydanticObjectId
from pydantic import EmailStr, Field

class UserRole(str, Enum):
    SECRETARIA = "SECRETARIA"
    PLANEJAMENTO = "PLANEJAMENTO"
    JURIDICO = "JURIDICO"
    CONTROLE_INTERNO = "CONTROLE_INTERNO"
    ADMIN = "ADMIN"

class User(Document):
    email: Indexed(EmailStr, unique=True)
    hashed_password: str
    full_name: Optional[str] = None
    job_title: Optional[str] = None
    secretaria_id: Optional[PydanticObjectId] = None
    role: UserRole = UserRole.SECRETARIA
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "users"
