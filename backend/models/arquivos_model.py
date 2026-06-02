from sqlalchemy import Column, Integer, Text, String, BigInteger, text, TIMESTAMP
from sqlalchemy.orm import relationship
from database.database import Base

class ArquivosModel(Base):
    __tablename__ = "arquivos"
    id = Column(Integer, primary_key=True, autoincrement=True)
    url_original = Column(String(1000), nullable=True)
    caminho_local = Column(String(500), nullable=True)
    nome_original = Column(String(255), nullable=False)
    mime_type = Column(String(100), nullable=True)
    tamanho = Column(BigInteger, nullable=True)
    criado_em = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )

    familias = relationship("Familias")
    personagens = relationship("Personagens")
    tipos = relationship("Tipos")
    poderes = relationship("Poderes")
    vulnerabilidades = relationship("Vulnerabilidades")
    lugares = relationship("Lugares")
    relacionamentos = relationship("Relacionamentos")
    linhagens = relationship("LinhagensDoppelganger")