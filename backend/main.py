from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from alembic import command
from alembic.config import Config

from api.V1.api import api_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Roda o "alembic upgrade head" apenas quando o servidor efetivamente
    # sobe (uma vez por processo), e não sempre que o módulo é importado.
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

    # reload=True aqui (chamando uvicorn.run programaticamente dentro do
    # próprio script) causa reimportação recursiva do main.py e um loop de
    # subprocessos. Para hot-reload em desenvolvimento, rode pelo terminal:
    #   uvicorn main:app --reload --host 127.0.0.1 --port 8000
    uvicorn.run("main:app", host="127.0.0.1", port=8000, log_level="info")
