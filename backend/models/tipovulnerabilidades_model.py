from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from database.database import Base

class TipoVulnerabilidadesModel(Base):
    __tablename__='tipo_vulnerabilidades'
    
    tipo_id: Mapped[int] = mapped_column(
        ForeignKey("tipos.id"),
        primary_key=True
    )

    vulnerabilidade_id: Mapped[int] = mapped_column(
        ForeignKey("vulnerabilidades.id"),
        primary_key=True
    )
