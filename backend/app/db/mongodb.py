from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.core.config import settings
from app.models.user import User
from app.models.document import DocumentFile
from app.models.secretaria import Secretaria
from app.models.processo import ProcessoCompra, ItemCompra, PesquisaPreco
from app.models.planning import DocumentoPlanejamento
from app.models.workflow import WorkflowEtapa
from app.models.audit import LogAcao

async def init_db():
    client = AsyncIOMotorClient(settings.MONGODB_URL)
    await init_beanie(
        database=client[settings.MONGODB_DB_NAME],
        document_models=[
            User,
            DocumentFile,
            Secretaria,
            ProcessoCompra,
            ItemCompra,
            PesquisaPreco,
            DocumentoPlanejamento,
            WorkflowEtapa,
            LogAcao
        ]
    )
