from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from database.database import Base

class PersonagemDoppelgangerModel(Base):
    __tablename__='personagem_doppelganger'
    personagem_id: Mapped[int] = mapped_column(
        ForeignKey("personagens.id"),
        primary_key=True
    )

    linhagem_id: Mapped[int] = mapped_column(
        ForeignKey("linhagens_doppelganger.id"),
        primary_key=True
    )