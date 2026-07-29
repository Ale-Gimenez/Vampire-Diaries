from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from database.database import Base

class PersonagemTiposModel(Base):
    __tablename__='personagem_tipos'
    
    personagem_id: Mapped[int] = mapped_column(
        ForeignKey("personagens.id"),
        primary_key=True
    )

    tipo_id: Mapped[int] = mapped_column(
        ForeignKey("tipos.id"),
        primary_key=True
    )