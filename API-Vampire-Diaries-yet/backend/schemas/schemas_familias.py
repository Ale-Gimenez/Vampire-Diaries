from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import Optional

class FamiliasResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    nome: str
    arquivo_id: int

class CreateFamilias(BaseModel):
    nome: str
    url_arquivo: str

class UpdateFamilia(BaseModel):
    nome: Optional[str] = None
    url_arquivo: Optional[str] = None