import os
from contextlib import asynccontextmanager
import pymysql
from pymysql.constants import CLIENT
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from alembic import command
from alembic.config import Config
from api.V1.api import api_router

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_POPULACAO = os.path.join(BASE_DIR, "database", "populacao_com_imagens.sql")


def popular_banco_se_vazio():
    """Roda o script de população (INSERTs iniciais) apenas se o banco
    ainda estiver vazio. Assim é seguro rodar isso toda vez que o
    servidor sobe (inclusive a cada reload em desenvolvimento) sem
    duplicar dados nem estourar erro de chave duplicada."""
    conn = pymysql.connect(
        host="localhost",
        port=3306,
        user="root",
        password="root",
        database="tvd",
        connect_timeout=10,
        client_flag=CLIENT.MULTI_STATEMENTS,  # necessário p/ rodar o .sql inteiro de uma vez
    )
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM personagens")
            (total,) = cur.fetchone()
            if total > 0:
                print(f"[main.py] Banco já populado ({total} personagens). Pulando população.", flush=True)
                return

            print("[main.py] Banco vazio. Rodando script de população...", flush=True)
            with open(ARQUIVO_POPULACAO, encoding="utf-8") as f:
                script_sql = f.read()

            cur.execute(script_sql)
            while cur.nextset():
                pass

        conn.commit()
        print("[main.py] População concluída com sucesso.", flush=True)
    except Exception:
        conn.rollback()
        print("[main.py] ERRO ao popular o banco:", flush=True)
        import traceback
        traceback.print_exc()
        raise
    finally:
        conn.close()

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("[main.py] Iniciando migração do Alembic (upgrade head)...", flush=True)
    try:
        config = Config("alembic.ini")
        command.upgrade(config, "head")
        print("[main.py] Migração concluída com sucesso.", flush=True)
    except Exception:
        print("[main.py] ERRO durante a migração do Alembic:", flush=True)
        import traceback
        traceback.print_exc()
        raise

    popular_banco_se_vazio()
    yield


app = FastAPI(title="API de The Vampire Diaries", lifespan=lifespan)

origins = [
    "http://localhost:4200",
    "http://0.0.0.0",
    "http://localhost",
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, log_level="info")