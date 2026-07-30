from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import Optional

class ArquivosResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    url_original: str
    caminho_local: Optional[str] = None
    nome_original: str
    mime_type: Optional[str] = None
    tamanho: Optional[int] = None
    criado_em: datetime

class CreateArquivos(BaseModel):
    url_orginal: str

class UpdateArquivo(BaseModel):
    url_original: Optional[str] = None