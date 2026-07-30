from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database.database import Base

class LinhagensDoppelgangerModel(Base):
    __tablename__='linhagens_doppelganger'
    id = Column(Integer(), primary_key=True)
    nome = Column(String(100))
    arquivo_id = Column(Integer(), ForeignKey('arquivos.id'), nullable=True)

    arquivo = relationship("ArquivosModel")
    personagens = relationship("PersonagensModel", secondary="personagem_doppelganger", back_populates="doppelgangers")
