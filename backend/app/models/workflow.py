from typing import Optional
from datetime import datetime
from enum import Enum
from beanie import Document, PydanticObjectId
from pydantic import Field

class WorkflowStageType(str, Enum):
    SOLICITACAO = "SOLICITACAO"
    ANALISE_PLANEJAMENTO = "ANALISE_PLANEJAMENTO"
    REVISAO_JURIDICA = "REVISAO_JURIDICA"
    REVISAO_CONTROLE_INTERNO = "REVISAO_CONTROLE_INTERNO"
    APROVACAO_FINAL = "APROVACAO_FINAL"

class WorkflowStatus(str, Enum):
    PENDENTE = "PENDENTE"
    EM_ANDAMENTO = "EM_ANDAMENTO"
    CONCLUIDA = "CONCLUIDA"
    DEVOLVIDA = "DEVOLVIDA"

class WorkflowEtapa(Document):
    process_id: PydanticObjectId
    stage_type: WorkflowStageType
    responsible_id: Optional[PydanticObjectId] = None
    status: WorkflowStatus = WorkflowStatus.PENDENTE
    observations: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "workflow_etapas"
