from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import Optional

class TipoPoderesResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    tipo_id: int
    poder_id: int

class CreateTipoPoderes(BaseModel):
    tipo: str
    poderes: str

class UpdateTipoPoder(BaseModel):
    tipo: Optional[str] = None
    poderes: Optional[str] = None