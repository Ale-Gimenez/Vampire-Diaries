from datetime import datetime
from pydantic import BaseModel, ConfigDict #ConfigDict para exibir de forma organizada
from create import CreateArquivos, CreateFamilias, CreateLinhagensDoppelganger, CreateLugares, CreatePersonagemDoppelganger, CreatePersonagemLugares, CreatePersonagemTipos, CreatePersonagens, CreatePoderes, CreateRelacionamentos, CreateTipoPoderes, CreateTipos, CreateTipoVulnerabilidades, CreateVulnerabilidades
from update import UpdateArquivo, UpdateFamilia, UpdateLinhagemDoppelganger, UpdateLugar, UpdatePersonagemDoppelganger, UpdatePersonagemLugar, UpdatePersonagemTipo, UpdatePersonagem, UpdatePoder, UpdateRelacionamento, UpdateTipoPoder, UpdateTipo, UpdateTipoVulnerabilidade, UpdateVulnerabilidade

#parte para exibir de forma organizada:
class ArquivosResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    url_original: str
    caminho_local: str
    nome_original: str
    mime_type: str
    tamanho: int
    criado_em: datetime

class FamiliasResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    nome: str
    arquivo_id: int

class PersonagensResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    nome: str
    descricao: str
    familia_id: int
    arquivo_id: int

class TiposResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    nome: str
    historia_origem: str
    arquivo_id: int

class PoderesResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    nome: str
    descricao: str
    arquivo_id: int

class VulnerabilidadesResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    nome: str
    descricao: str
    arquivo_id: int

class LugaresResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    nome: str
    descricao: str
    arquivo_id: int

class RelacionamentosResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    personagem1_id: int
    personagem2_id: int
    tipo_relacao: str
    arquivo_id: int

class LinhagensDopperlgangerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    nome: str
    arquivo_id: int

class PersonagemTiposResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    personagem_id: int
    tipo_id: int

class TipoPoderesResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    tipo_id: int
    poder_id: int

class TipoVulnerabilidadesResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    tipo_id: int
    vulnerabilidade_id: int

class PersonagemLugaresResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    personagem_id: int
    lugar_id: int

class PersonagemDoppelgangerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    personagem_id: int
    linhagem_id: int