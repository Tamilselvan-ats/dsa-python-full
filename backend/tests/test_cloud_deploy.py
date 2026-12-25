import importlib.util
import sys
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[1]
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

from sqlalchemy import create_engine  # noqa: E402

# Load Settings class without polluting app.config's cached module singleton
# before milestone test modules override DATABASE_URL.
_config_spec = importlib.util.spec_from_file_location(
    "_isolated_app_config", BACKEND_ROOT / "app" / "config.py"
)
assert _config_spec and _config_spec.loader
_config_mod = importlib.util.module_from_spec(_config_spec)
_config_spec.loader.exec_module(_config_mod)
Settings = _config_mod.Settings


def test_postgres_url_normalization():
    s1 = Settings(_env_file=None, database_url="postgres://user:pass@host.neon.tech/neondb?sslmode=require")
    assert s1.normalized_database_url == "postgresql+psycopg://user:pass@host.neon.tech/neondb?sslmode=require"
    assert s1.is_sqlite is False

    s2 = Settings(_env_file=None, database_url="postgresql://user:pass@host.neon.tech/neondb?sslmode=require")
    assert s2.normalized_database_url == "postgresql+psycopg://user:pass@host.neon.tech/neondb?sslmode=require"
    assert s2.is_sqlite is False

    s3 = Settings(_env_file=None, database_url="postgresql+psycopg://user:pass@host/db")
    assert s3.normalized_database_url == "postgresql+psycopg://user:pass@host/db"
    assert s3.is_sqlite is False


def test_sqlite_url_remains_default_compatible():
    s = Settings(_env_file=None, database_url="sqlite:///./academy.db")
    assert s.normalized_database_url == "sqlite:///./academy.db"
    assert s.is_sqlite is True


def test_cors_origins_strips_whitespace_and_trailing_slashes():
    s = Settings(
        _env_file=None,
        cors_origins=" https://my-app.vercel.app/ , http://localhost:5173/ , ",
        cors_origin_regex=r"^https://.*\.vercel\.app$",
    )
    assert s.cors_origin_list == ["https://my-app.vercel.app", "http://localhost:5173"]
    assert s.cors_origin_regex == r"^https://.*\.vercel\.app$"


def test_psycopg_dialect_loads_with_sqlalchemy():
    # Ensures SQLAlchemy can instantiate a psycopg v3 engine without opening a network socket.
    engine = create_engine("postgresql+psycopg://user:pass@localhost:5432/testdb")
    try:
        assert engine.dialect.name == "postgresql"
        assert engine.dialect.driver == "psycopg"
    finally:
        engine.dispose()
