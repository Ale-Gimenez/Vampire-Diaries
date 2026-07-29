from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import Optional

class PersonagemTiposResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    personagem_id: int
    tipo_id: int

class CreatePersonagemTipos(BaseModel):
    personagem: str
    tipo: str

class UpdatePersonagemTipo(BaseModel):
    personagem: Optional[str] = None
    tipo: Optional[str] = None