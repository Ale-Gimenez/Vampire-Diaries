from pydantic import BaseModel

#parte para adicionar al banco:
class CreateArquivos(BaseModel):
    url_orginal: str

class CreateFamilias(BaseModel):
    nome: str
    url_arquivo: str

class CreatePersonagens(BaseModel):
    nome: str
    descricao: str
    familia: str
    url_arquivo: str

class CreateTipos(BaseModel):
    nome: str
    historia_origem: str
    url_arquivo: str

class CreatePoderes(BaseModel):
    nome: str
    descricao: str
    url_arquivo: str

class CreateVulnerabilidades(BaseModel):
    nome: str
    descricao: str
    url_arquivo: str

class CreateLugares(BaseModel):
    nome: str
    descricao: str
    url_arquivo: str

class CreateRelacionamentos(BaseModel):
    personagem1: str
    personagem2: str
    tipo_relacao: str
    url_arquivo: str

class CreateLinhagensDoppelganger(BaseModel):
    nome: str
    url_arquivo: str

class CreatePersonagemTipos(BaseModel):
    personagem: str
    tipo: str

class CreateTipoPoderes(BaseModel):
    tipo: str
    poderes: str

class CreateTipoVulnerabilidades(BaseModel):
    tipo: str
    vulnerabilidades: str

class CreatePersonagemLugares(BaseModel):
    personagem: str
    lugares: str

class CreatePersonagemDoppelganger(BaseModel):
    personagem: str
    linhagem: str