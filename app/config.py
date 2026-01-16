import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

ENV_PATH = Path(".env")
ENV_EXISTS = ENV_PATH.exists()

if ENV_EXISTS:
    load_dotenv(dotenv_path=ENV_PATH)
else:
    load_dotenv()


def _get_int(name: str, default: int) -> int:
    v = os.getenv(name, "").strip()
    return int(v) if v else default


def _get_optional_int(name: str):
    v = os.getenv(name, "").strip()
    if not v:
        return None
    try:
        return int(v)
    except ValueError:
        return None


def _get_bool01(name: str, default: bool) -> bool:
    v = os.getenv(name, "").strip()
    if not v:
        return default
    return v in ("1", "true", "True", "yes", "YES", "on", "ON")


@dataclass(frozen=True)
class Settings:
    env_exists: bool = ENV_EXISTS
    demo_mode: bool = (not ENV_EXISTS) or (os.getenv("DB_NAME", "").strip() == "")

    # Where to store local files (sqlite sessions, demo db, logs, counters, etc.)
    data_dir: str = os.getenv("DATA_DIR", "data")

    # DB (MySQL)
    db_host: str = os.getenv("DB_HOST", "127.0.0.1")
    db_port: int = _get_int("DB_PORT", 3306)
    db_user: str = os.getenv("DB_USER", "root")
    db_password: str = os.getenv("DB_PASSWORD", "")
    db_name: str = os.getenv("DB_NAME", "")

    # Demo DB (SQLite)
    demo_db_path: str = os.getenv("DEMO_DB_PATH", "")  # optional override

    # App
    secret_key: str = os.getenv("APP_SECRET_KEY", "demo-secret-change-me")
    session_cookie_name: str = os.getenv("SESSION_COOKIE_NAME", "kb_admin_session")
    cookie_secure: bool = _get_bool01("COOKIE_SECURE", False)

    # Media
    media_dir: str = os.getenv("MEDIA_DIR", "media")
    max_upload_mb: int = _get_int("MAX_UPLOAD_MB", 15)

    # HuggingFace
    hf_token: str = os.getenv("HF_TOKEN", "").strip()

    # Embeddings
    embed_enabled: bool = _get_bool01("EMBED_ENABLED", True)
    embed_model_id: str = os.getenv("EMBED_MODEL_ID", "google/embeddinggemma-300m")
    embed_device: str = os.getenv("EMBED_DEVICE", "cpu")
    embed_truncate_dim: int | None = _get_optional_int("EMBED_TRUNCATE_DIM")

    @property
    def sessions_db_path(self) -> str:
        return os.path.join(self.data_dir, "sessions.sqlite3")

    @property
    def demo_db_effective_path(self) -> str:
        # if DEMO_DB_PATH not set, store in DATA_DIR
        if self.demo_db_path.strip():
            return self.demo_db_path.strip()
        return os.path.join(self.data_dir, "demo.sqlite3")

    @property
    def log_file_path(self) -> str:
        return os.path.join(self.data_dir, "app.log")


settings = Settings()