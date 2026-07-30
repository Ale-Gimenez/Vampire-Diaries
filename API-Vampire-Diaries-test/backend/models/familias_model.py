from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database.database import Base

class FamiliasModel(Base):
    __tablename__='familias'
    id = Column(Integer(), primary_key=True)
    nome = Column(String(100), nullable=False)
    arquivo_id = Column(Integer(), ForeignKey('arquivos.id'), nullable=True)

    arquivo = relationship("ArquivosModel")
    personagens = relationship("PersonagensModel", back_populates="familia")