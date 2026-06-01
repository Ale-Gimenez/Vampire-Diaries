from typing import Optional
from pydantic import BaseModel

#parte para actualizar
class UpdateArquivo(BaseModel):
    url_original: Optional[str] = None

class UpdateFamilia(BaseModel):
    nome: Optional[str] = None
    url_arquivo: Optional[str] = None

class UpdatePersonagem(BaseModel):
    nome: Optional[str] = None
    descricao: Optional[str] = None
    familia: Optional[str] = None
    url_arquivo: Optional[str] = None

class UpdateTipo(BaseModel):
    nome: Optional[str] = None
    historia_origem: Optional[str] = None
    url_arquivo: Optional[str] = None

class UpdatePoder(BaseModel):
    nome: Optional[str] = None
    descricao: Optional[str] = None
    url_arquivo: Optional[str] = None

class UpdateVulnerabilidade(BaseModel):
    nome: Optional[str] = None
    descricao: Optional[str] = None
    url_arquivo: Optional[str] = None

class UpdateLugar(BaseModel):
    nome: Optional[str] = None
    descricao: Optional[str] = None
    url_arquivo: Optional[str] = None

class UpdateRelacionamento(BaseModel):
    personagem1: Optional[str] = None
    personagem2: Optional[str] = None
    tipo_relacao: Optional[str] = None
    url_arquivo: Optional[str] = None

class UpdateLinhagemDoppelganger(BaseModel):
    nome: Optional[str] = None
    url_arquivo: Optional[str] = None

class UpdatePersonagemTipo(BaseModel):
    personagem: Optional[str] = None
    tipo: Optional[str] = None

class UpdateTipoPoder(BaseModel):
    tipo: Optional[str] = None
    poderes: Optional[str] = None

class UpdateTipoVulnerabilidade(BaseModel):
    tipo: Optional[str] = None
    vulnerabilidades: Optional[str] = None

class UpdatePersonagemLugar(BaseModel):
    personagem: Optional[str] = None
    lugares: Optional[str] = None

class UpdatePersonagemDoppelganger(BaseModel):
    personagem: Optional[str] = None
    linhagem: Optional[str] = None