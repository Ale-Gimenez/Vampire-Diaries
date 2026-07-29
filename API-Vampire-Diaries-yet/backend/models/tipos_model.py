from sqlalchemy import Column, Integer, Text, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from database.database import Base

class TiposModel(Base):
    __tablename__='tipos'
    id = Column(Integer(), primary_key=True)
    nome = Column(String(100), nullable=False)
    historia_origem = Column(Text)
    arquivo_id = Column(Integer(), ForeignKey('arquivos.id'), nullable=True)

    arquivo = relationship("ArquivosModel")
    personagens = relationship("PersonagensModel", secondary="personagem_tipos", back_populates="tipos")
    poderes = relationship("PoderesModel", secondary="tipo_poderes", back_populates="tipos")
    vulnerabilidades = relationship("VulnerabilidadesModel", secondary="tipo_vulnerabilidades", back_populates="tipos")