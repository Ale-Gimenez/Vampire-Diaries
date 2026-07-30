from typing import ClassVar
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.orm import declarative_base

class Settings(BaseSettings):
    API_V1_STR: str = '/api/v1' #para caso tenha várias versões na API

    DB_URL: str = "mysql+pymysql://root:root@localhost:3306/tvd"

    DBBaseModel: ClassVar = declarative_base() #criar automaticamente as tabelas

    model_config = SettingsConfigDict(case_sensitive=False, env_file=".env")

settings = Settings()
