from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import Optional

class TipoVulnerabilidadesResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    tipo_id: int
    vulnerabilidade_id: int

class CreateTipoVulnerabilidades(BaseModel):
    tipo: str
    vulnerabilidades: str

class UpdateTipoVulnerabilidade(BaseModel):
    tipo: Optional[str] = None
    vulnerabilidades: Optional[str] = None