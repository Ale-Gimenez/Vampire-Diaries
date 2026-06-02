from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import Optional

class ArquivosResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    url_original: str
    caminho_local: str
    nome_original: str
    mime_type: str
    tamanho: int
    criado_em: datetime

class CreateArquivos(BaseModel):
    url_orginal: str

class UpdateArquivo(BaseModel):
    url_original: Optional[str] = None