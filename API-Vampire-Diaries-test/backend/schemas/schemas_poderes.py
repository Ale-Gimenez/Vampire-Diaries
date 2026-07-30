from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import Optional

class PoderesResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    nome: str
    descricao: str
    arquivo_id: int

class CreatePoderes(BaseModel):
    nome: str
    descricao: str
    url_arquivo: str

class UpdatePoder(BaseModel):
    nome: Optional[str] = None
    descricao: Optional[str] = None
    url_arquivo: Optional[str] = None