from sqlalchemy import Column, Integer, Text, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from database.database import Base

class VulnerabilidadesModel(Base):
    __tablename__='vulnerabilidades'
    id = Column(Integer(), primary_key=True)
    nome = Column(String(100), nullable=False)
    descricao = Column(Text)
    arquivo_id = Column(Integer(), ForeignKey('arquivos.id'), nullable=True)

    arquivo = relationship("ArquivosModel")
    tipos = relationship("TiposModel", secondary="tipo_vulnerabilidades", back_populates="vulnerabilidades")
