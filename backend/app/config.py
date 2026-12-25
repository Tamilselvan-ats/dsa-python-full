from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[2]
BACKEND_ROOT = Path(__file__).resolve().parents[1]


class Settings(BaseSettings):
    """Application settings loaded from environment / repo-root .env.

    Secret API keys are kept strictly server-side and must never be serialized
    into API responses or passed to the frontend.
    """

    model_config = SettingsConfigDict(
        env_file=str(PROJECT_ROOT / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Personal Coding Academy API"
    api_prefix: str = "/api/v1"
    database_url: str = f"sqlite:///{(BACKEND_ROOT / 'academy.db').as_posix()}"
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"
    cors_origin_regex: str = ""

    # Optional AI Tutor configuration (server-side only)
    ai_provider: str = "gemini"
    gemini_api_key: str = ""
    gemini_model: str = "gemini-2.5-flash"
    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"
    openai_base_url: str = ""
    anthropic_api_key: str = ""
    anthropic_model: str = "claude-3-5-sonnet-latest"
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.1"

    @property
    def normalized_database_url(self) -> str:
        """Normalize Postgres URLs (e.g. Neon) to use the psycopg v3 SQLAlchemy driver."""
        url = self.database_url.strip()
        if url.startswith("postgres://"):
            return "postgresql+psycopg://" + url[len("postgres://") :]
        if url.startswith("postgresql://"):
            return "postgresql+psycopg://" + url[len("postgresql://") :]
        return url

    @property
    def is_sqlite(self) -> bool:
        return self.normalized_database_url.startswith("sqlite")

    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip().rstrip("/") for o in self.cors_origins.split(",") if o.strip()]

    def provider_configured(self, provider: str | None = None) -> bool:
        target = (provider or self.ai_provider).lower().strip()
        if target == "gemini":
            return bool(self.gemini_api_key.strip())
        if target == "openai":
            return bool(self.openai_api_key.strip())
        if target == "anthropic":
            return bool(self.anthropic_api_key.strip())
        if target == "ollama":
            return bool(self.ollama_base_url.strip())
        return False

    def public_provider_status(self) -> dict:
        """Safe status summary with zero secret material."""
        return {
            "active_default_provider": self.ai_provider.lower().strip(),
            "providers": [
                {
                    "id": "gemini",
                    "label": "Google Gemini",
                    "configured": bool(self.gemini_api_key.strip()),
                    "default_model": self.gemini_model,
                    "env_var": "GEMINI_API_KEY",
                },
                {
                    "id": "openai",
                    "label": "OpenAI / Compatible",
                    "configured": bool(self.openai_api_key.strip()),
                    "default_model": self.openai_model,
                    "env_var": "OPENAI_API_KEY",
                },
                {
                    "id": "anthropic",
                    "label": "Anthropic Claude",
                    "configured": bool(self.anthropic_api_key.strip()),
                    "default_model": self.anthropic_model,
                    "env_var": "ANTHROPIC_API_KEY",
                },
                {
                    "id": "ollama",
                    "label": "Ollama (Local)",
                    "configured": bool(self.ollama_base_url.strip()),
                    "default_model": self.ollama_model,
                    "env_var": "OLLAMA_BASE_URL",
                },
            ],
        }


settings = Settings()
