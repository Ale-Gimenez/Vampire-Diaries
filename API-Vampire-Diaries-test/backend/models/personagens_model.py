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
    
    arquivo = relationship("ArquivosModel")
    familia = relationship("FamiliasModel", back_populates="personagens")
    tipos = relationship("TiposModel", secondary="personagem_tipos", back_populates="personagens")
    lugares = relationship("LugaresModel", secondary="personagem_lugares", back_populates="personagens")
    doppelgangers = relationship("LinhagensDoppelgangerModel", secondary="personagem_doppelganger", back_populates="personagens")