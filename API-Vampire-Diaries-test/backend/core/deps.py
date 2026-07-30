from collections.abc import Generator
from sqlalchemy.orm import Session
from database.database import SessionLocal

def get_session() -> Generator[Session, None, None]:
    session: Session = SessionLocal()
    try:
        yield session
    finally:
        session.close()