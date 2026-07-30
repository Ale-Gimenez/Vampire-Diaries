from fastapi import APIRouter

from api.V1.routes import arquivos
from api.V1.routes import familia
from api.V1.routes import personagem
from api.V1.routes import tipo
from api.V1.routes import lugar
from api.V1.routes import poder
from api.V1.routes import vulnerabilidade
from api.V1.routes import doppelganger
from api.V1.routes import relacionamento

api_router = APIRouter()

api_router.include_router(arquivos.router, prefix="/arquivos", tags=["arquivos"])
api_router.include_router(familia.router, prefix="/familia", tags=["familia"])
api_router.include_router(personagem.router, prefix="/personagem", tags=["personagem"])
api_router.include_router(tipo.router, prefix="/tipo", tags=["tipo"])
api_router.include_router(lugar.router, prefix="/lugar", tags=["lugar"])
api_router.include_router(poder.router, prefix="/poder", tags=["poder"])
api_router.include_router(vulnerabilidade.router, prefix="/vulnerabilidade", tags=["vulnerabilidade"])
api_router.include_router(doppelganger.router, prefix="/doppelganger", tags=["doppelganger"])
api_router.include_router(relacionamento.router, prefix="/relacionamento", tags=["relacionamento"])