from typing import Optional
from datetime import datetime
from enum import Enum
from beanie import Document, PydanticObjectId
from pydantic import Field

class ProcessStatus(str, Enum):
    RASCUNHO = "RASCUNHO"
    EM_ANALISE = "EM_ANALISE"
    AGUARDANDO_JURIDICO = "AGUARDANDO_JURIDICO"
    AGUARDANDO_CONTROLE_INTERNO = "AGUARDANDO_CONTROLE_INTERNO"
    APROVADO = "APROVADO"
    CANCELADO = "CANCELADO"

class ProcessoCompra(Document):
    process_number: str
    year: int
    secretaria_id: Optional[PydanticObjectId] = None
    summary_object: str
    status: ProcessStatus = ProcessStatus.RASCUNHO
    creator_id: Optional[PydanticObjectId] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "processos_compra"

class ItemCompra(Document):
    process_id: PydanticObjectId
    document_id: Optional[PydanticObjectId] = None
    description: str
    catmat_code: Optional[str] = None
    unit: str
    quantity: float
    avg_historical_quantity: Optional[float] = None
    observations: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "itens_compra"

class PriceSource(str, Enum):
    INTERNO = "INTERNO"
    PNCP = "PNCP"
    PAINEL_PRECOS = "PAINEL_PRECOS"
    BANCO_PRECOS = "BANCO_PRECOS"
    FONTE_PRECOS = "FONTE_PRECOS"
    OUTRO = "OUTRO"

class PesquisaPreco(Document):
    item_id: PydanticObjectId
    source: PriceSource = PriceSource.OUTRO
    source_description: str
    supplier_cnpj: Optional[str] = None
    supplier_name: Optional[str] = None
    unit_price: float
    collection_date: datetime
    reference_link: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "pesquisas_preco"
