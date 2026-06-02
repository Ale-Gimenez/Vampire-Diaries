from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import Optional

class PersonagensResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    nome: str
    descricao: str
    familia_id: int
    arquivo_id: int

class CreatePersonagens(BaseModel):
    nome: str
    descricao: str
    familia: str
    url_arquivo: str

class UpdatePersonagem(BaseModel):
    nome: Optional[str] = None
    descricao: Optional[str] = None
    familia: Optional[str] = None
    url_arquivo: Optional[str] = None