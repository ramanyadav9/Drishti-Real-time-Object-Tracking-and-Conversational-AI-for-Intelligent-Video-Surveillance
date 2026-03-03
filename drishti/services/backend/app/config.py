"""
Drishti - Application Configuration
Pydantic BaseSettings with environment variable support.
"""

from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # App
    app_name: str = "Drishti"
    debug: bool = False
    secret_key: str = "change-me-in-production"
    api_v1_prefix: str = "/api/v1"

    # PostgreSQL
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/drishti_db"
    database_url_sync: str = "postgresql://postgres:postgres@localhost:5432/drishti_db"

    # Redis (WSL)
    redis_url: str = "redis://localhost:6379/0"

    # JWT Auth
    jwt_secret: str = "change-me-jwt-secret"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 480  # 8 hours

    # AI Pipeline
    yolo_model: str = "ai_models/yolov8n.pt"
    face_model: str = "buffalo_l"
    similarity_threshold: float = 0.50
    face_quality_threshold: float = 0.60
    target_fps: int = 30
    detection_log_interval_sec: float = 5.0

    # FAISS
    embedding_dim: int = 512
    faiss_index_file: str = "data/faces_clean/index.faiss"
    faiss_meta_file: str = "data/faces_clean/meta.pkl"

    # Storage paths
    data_dir: str = "data"
    faces_dir: str = "data/faces_clean"
    snapshots_dir: str = "data/snapshots"
    logs_dir: str = "data/logs"

    # Model process management
    model_port_start: int = 8200
    model_port_end: int = 8299

    # Severity levels (1-10 scale)
    severity_detection: int = 2
    severity_state_change: int = 3
    severity_zone_entry: int = 4
    severity_zone_exit: int = 3
    severity_loitering_alert: int = 5
    severity_restricted_breach: int = 9

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8", "extra": "ignore"}


@lru_cache()
def get_settings() -> Settings:
    return Settings()
