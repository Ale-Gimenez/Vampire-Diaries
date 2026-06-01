from typing import ClassVar
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.orm import declarative_base

class Settings(BaseSettings):
    API_V1_STR: str = '/api/v1' #para caso tenha várias versões na API
    # API_V2_STR: str = '/api/v2' #outra versão exemplo

    DB_URL: str = "postgresql+asyncpg://postgres:root@127.0.0.1:5432/desenhos20"

    DBBaseModel: ClassVar = declarative_base() #criar automaticamente as tabelas

    model_config = SettingsConfigDict(case_sensitive=False, env_file="env")

settings = Settings()
