from sqlalchemy import Column, Integer, Text, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from database.database import Base

class PersonagensModel(Base):
    __tablename__='personagens'
    id = Column(Integer(), primary_key=True)
    nome = Column(String(100), nullable=False)
    descricao = Column(Text)
    familia_id = Column(Integer, ForeignKey('familias.id'), nullable=True)
    arquivo_id = Column(Integer(), ForeignKey('arquivos.id'), nullable=True)
    
    arquivo = relationship("Arquivos")
    familia = relationship("Familias", back_populates="personagens")
    tipos = relationship("Tipos", secondary="personagem_tipos", back_populates="personagens")
    lugares = relationship("Lugares", secondary="personagem_lugares", back_populates="personagens")
    doppelgangers = relationship("LinhagensDoppelganger", secondary="personagem_doppelganger", back_populates="personagens")