from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_columns
from database.database import Base

class PersonagemLugaresModel(Base):
    __tablename__='personagem_lugares'
    
    personagem_id: Mapped[int] = mapped_columns(
        ForeignKey("personagens.id"),
        primary_key=True
    )

    lugar_id: Mapped[int] = mapped_columns(
        ForeignKey("lugares.id"),
        primary_key=True
    )