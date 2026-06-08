from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import Optional

class TiposResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    nome: str
    historia_origem: str
    arquivo_id: int

class CreateTipos(BaseModel):
    nome: str
    historia_origem: str
    url_arquivo: str

class UpdateTipo(BaseModel):
    nome: Optional[str] = None
    historia_origem: Optional[str] = None
    url_arquivo: Optional[str] = None