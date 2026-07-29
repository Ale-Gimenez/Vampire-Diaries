from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database.database import Base

class RelacionamentosModel(Base):
    __tablename__='relacionamentos'
    id = Column(Integer(), primary_key=True)
    personagem1_id = Column(Integer, ForeignKey('personagens.id'))
    personagem2_id = Column(Integer, ForeignKey('personagens.id'))
    tipo_relacao = Column(String(50))
    arquivo_id = Column(Integer(), ForeignKey('arquivos.id'), nullable=True)

    arquivo = relationship("ArquivosModel")
    personagem1 = relationship("PersonagensModel", foreign_keys=[personagem1_id])
    personagem2 = relationship("PersonagensModel", foreign_keys=[personagem2_id])
