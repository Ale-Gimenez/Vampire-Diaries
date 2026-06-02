from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_columns
from database.database import Base

class TipoPoderesModel(Base):
    __tablename__='tipo_poderes'
    
    tipo_id: Mapped[int] = mapped_columns(
        ForeignKey("tipos.id"),
        primary_key=True
    )

    poder_id: Mapped[int] = mapped_columns(
        ForeignKey("poderes.id"),
        primary_key=True
    )   