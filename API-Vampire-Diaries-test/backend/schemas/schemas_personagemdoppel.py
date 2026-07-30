from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import Optional

class PersonagemDoppelgangerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    personagem_id: int
    linhagem_id: int

class CreatePersonagemDoppelganger(BaseModel):
    personagem: str
    linhagem: str

class UpdatePersonagemDoppelganger(BaseModel):
    personagem: Optional[str] = None
    linhagem: Optional[str] = None