from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import Optional

class PersonagemLugaresResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    personagem_id: int
    lugar_id: int

class CreatePersonagemLugares(BaseModel):
    personagem: str
    lugares: str

class UpdatePersonagemLugar(BaseModel):
    personagem: Optional[str] = None
    lugares: Optional[str] = None