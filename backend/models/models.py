from sqlalchemy import Column, Integer, String, Text, ForeignKey, BigInteger, text, TIMESTAMP
from sqlalchemy.orm import relationship, Mapped, mapped_columns
from database.database import Base

class Arquivos(Base):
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


class Familias(Base):
    __tablename__='familias'
    id = Column(Integer(), primary_key=True)
    nome = Column(String(100), nullable=False)
    arquivo_id = Column(Integer(), ForeignKey('arquivos.id'), nullable=True)

    arquivo = relationship("Arquivos")
    personagens = relationship("Personagens", back_populates="familia")


class Personagens(Base):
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


class Tipos(Base):
    __tablename__='tipos'
    id = Column(Integer(), primary_key=True)
    nome = Column(String(100), nullable=False)
    historia_origem = Column(Text)
    arquivo_id = Column(Integer(), ForeignKey('arquivos.id'), nullable=True)

    arquivo = relationship("Arquivos")
    personagens = relationship("Personagens", secondary="personagem_tipos", back_populates="tipos")
    poderes = relationship("Poderes", secondary="tipo_poderes", back_populates="tipos")
    vulnerabilidades = relationship("Vulnerabilidades", secondary="tipo_vulnerabilidades", back_populates="tipos")


class Poderes(Base):
    __tablename__='poderes'
    id = Column(Integer(), primary_key=True)
    nome = Column(String(100), nullable=False)
    descricao = Column(Text)
    arquivo_id = Column(Integer(), ForeignKey('arquivos.id'), nullable=True)

    arquivo = relationship("Arquivos")
    tipos = relationship("Tipos", secondary="tipo_poderes", back_populates="poderes")


class Vulnerabilidades(Base):
    __tablename__='vulnerabilidades'
    id = Column(Integer(), primary_key=True)
    nome = Column(String(100), nullable=False)
    descricao = Column(Text)
    arquivo_id = Column(Integer(), ForeignKey('arquivos.id'), nullable=True)

    arquivo = relationship("Arquivos")
    tipos = relationship("Tipos", secondary="tipo_vulnerabilidades", back_populates="vulnerabilidades")


class Lugares(Base):
    __tablename__='lugares'
    id = Column(Integer(), primary_key=True)
    nome = Column(String(100), nullable=False)
    descricao = Column(Text)
    arquivo_id = Column(Integer(), ForeignKey('arquivos.id'), nullable=True)

    arquivo = relationship("Arquivos")
    personagens = relationship("Personagens", secondary="personagem_lugares", back_populates="lugares")


class Relacionamentos(Base):
    __tablename__='relacionamentos'
    id = Column(Integer(), primary_key=True)
    personagem1_id = Column(Integer, ForeignKey('personagens.id'))
    personagem2_id = Column(Integer, ForeignKey('personagens.id'))
    tipo_relacao = Column(String(50))
    arquivo_id = Column(Integer(), ForeignKey('arquivos.id'), nullable=True)

    arquivo = relationship("Arquivos")
    personagem1 = relationship("Personagens", foreign_keys=[personagem1_id])
    personagem2 = relationship("Personagens", foreign_keys=[personagem2_id])


class LinhagensDoppelganger(Base):
    __tablename__='linhagens_doppelganger'
    id = Column(Integer(), primary_key=True)
    nome = Column(String(100))
    arquivo_id = Column(Integer(), ForeignKey('arquivos.id'), nullable=True)

    arquivo = relationship("Arquivos")
    personagens = relationship("Personagens", secondary="personagem_doppelganger", back_populates="doppelgangers")


class PersonagemTipos(Base):
    __tablename__='personagem_tipos'
    
    personagem_id: Mapped[int] = mapped_columns(
        ForeignKey("personagens.id"),
        primary_key=True
    )

    tipo_id: Mapped[int] = mapped_columns(
        ForeignKey("tipos.id"),
        primary_key=True
    )


class TipoPoderes(Base):
    __tablename__='tipo_poderes'
    
    tipo_id: Mapped[int] = mapped_columns(
        ForeignKey("tipos.id"),
        primary_key=True
    )

    poder_id: Mapped[int] = mapped_columns(
        ForeignKey("poderes.id"),
        primary_key=True
    )    


class TipoVulnerabilidades(Base):
    __tablename__='tipo_vulnerabilidades'
    
    tipo_id: Mapped[int] = mapped_columns(
        ForeignKey("tipos.id"),
        primary_key=True
    )

    vulnerabilidade_id: Mapped[int] = mapped_columns(
        ForeignKey("vulnerabilidades.id"),
        primary_key=True
    )


class PersonagemLugares(Base):
    __tablename__='personagem_lugares'
    
    personagem_id: Mapped[int] = mapped_columns(
        ForeignKey("personagens.id"),
        primary_key=True
    )

    lugar_id: Mapped[int] = mapped_columns(
        ForeignKey("lugares.id"),
        primary_key=True
    )


class PersonagemDoppelganger(Base):
    __tablename__='personagem_doppelganger'
    personagem_id: Mapped[int] = mapped_columns(
        ForeignKey("personagens.id"),
        primary_key=True
    )

    linhagem_id: Mapped[int] = mapped_columns(
        ForeignKey("linhagens_doppelganger.id"),
        primary_key=True
    )