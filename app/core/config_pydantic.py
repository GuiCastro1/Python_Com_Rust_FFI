"""
Esse é um arquivo de configuração usando o pydantic, que serve como uma forma mais nova de carregar as informações do .env

"""
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

# 1. Encontra a raiz do seu projeto dinamicamente
# __file__ é "app/core/config_pydantic.py"
# .parent é "app/core/"
# .parent.parent é "app/"
# .parent.parent.parent é a raiz do seu projeto "api_com_ffi/"
BASE_DIR = Path(__file__).resolve().parent.parent.parent
ENV_FILE = BASE_DIR / ".env"


class Settings(BaseSettings):
    app_name: str
    api_key: str

    model_config = SettingsConfigDict(env_file=ENV_FILE, env_file_encoding="utf-8")

settings = Settings()

print(settings.api_key)
print(settings.app_name)
