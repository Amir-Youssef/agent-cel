"""
Configurações da aplicação usando Pydantic Settings
"""

from functools import lru_cache
from typing import Literal
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configurações da aplicação"""

    # API Keys
    anthropic_api_key: str = ""
    openai_api_key: str = ""

    # Configurações do Modelo
    model_provider: Literal["anthropic", "openai"] = "anthropic"
    model_name: str = "claude-3-5-sonnet-20241022"
    max_iterations: int = 10
    temperature: float = 0.7

    # Configurações da API
    api_host: str = "0.0.0.0"
    api_port: int = 8000

    # Configurações de Busca
    max_search_results: int = 5

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False
    )

    def get_api_key(self) -> str:
        """Retorna a chave de API apropriada baseada no provedor"""
        if self.model_provider == "anthropic":
            if not self.anthropic_api_key:
                raise ValueError("ANTHROPIC_API_KEY não configurada no .env")
            return self.anthropic_api_key
        elif self.model_provider == "openai":
            if not self.openai_api_key:
                raise ValueError("OPENAI_API_KEY não configurada no .env")
            return self.openai_api_key
        else:
            raise ValueError(f"Provedor desconhecido: {self.model_provider}")


@lru_cache()
def get_settings() -> Settings:
    """Retorna uma instância em cache das configurações"""
    return Settings()
