from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import Optional

class RelacionamentosResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    personagem1_id: int
    personagem2_id: int
    tipo_relacao: str
    arquivo_id: int

class CreateRelacionamentos(BaseModel):
    personagem1: str
    personagem2: str
    tipo_relacao: str
    url_arquivo: str

class UpdateRelacionamento(BaseModel):
    personagem1: Optional[str] = None
    personagem2: Optional[str] = None
    tipo_relacao: Optional[str] = None
    url_arquivo: Optional[str] = None