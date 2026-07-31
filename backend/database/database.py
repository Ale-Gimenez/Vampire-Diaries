from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# connect_timeout evita que a conexão fique travada para sempre, sem
# nenhum erro, caso o MySQL não responda por algum motivo (serviço parado,
# porta errada, firewall etc). Com isso, em vez de travar, vai estourar
# um erro claro em até 10 segundos.
print("[database.py] Conectando ao MySQL em localhost:3306...", flush=True)
engine_temp = create_engine(
    "mysql+pymysql://root:root@localhost:3306",
    connect_args={"connect_timeout": 10},
)
#usuario(root):contraseña@host:puerto/nombrebanco # Esto solo cuando el banco ya existe

with engine_temp.begin() as conn:
    conn.execute(text("CREATE DATABASE IF NOT EXISTS tvd"))
print("[database.py] Banco 'tvd' OK (criado ou já existente).", flush=True)

SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/tvd"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"connect_timeout": 10},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Dependencia para obtener la sesión en las rutas
# En este caso sirve para todas las operaciones del CRUD
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()