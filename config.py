"""SkinAI uygulama yapılandırması.

Tüm gizli anahtarlar ve ortam ayarları .env dosyasından güvenli şekilde okunur.
Bu modül istemci tarafına (HTML/JS) asla doğrudan aktarılmaz.
"""

from __future__ import annotations

import os
import secrets
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"

# Spyder veya farklı çalışma dizinlerinden başlatılsa bile proje kökündeki .env okunur.
load_dotenv(dotenv_path=ENV_PATH, override=False)


def _get_bool(env_name: str, default: bool = False) -> bool:
    raw = os.getenv(env_name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "evet", "on"}


def _get_int(env_name: str, default: int, minimum: int = 1) -> int:
    raw = os.getenv(env_name)
    if raw is None:
        return default
    try:
        value = int(raw.strip())
    except ValueError:
        return default
    return max(minimum, value)


_PLACEHOLDER_MARKERS = (
    "buraya_",
    "your_api_key",
    "your_gemini",
    "api_key_here",
    "ornek_",
    "example",
    "changeme",
    "replace_me",
)


def is_api_key_configured(key: str | None) -> bool:
    """API anahtarının boş veya yer tutucu (placeholder) olmadığını doğrular."""
    if not key:
        return False
    cleaned = key.strip()
    if len(cleaned) < 16:
        return False
    lowered = cleaned.lower()
    if any(marker in lowered for marker in _PLACEHOLDER_MARKERS):
        return False
    return True


class Config:
    """Flask ve SkinAI servis ayarları."""

    BASE_DIR: Path = BASE_DIR
    DATABASE_PATH: Path = BASE_DIR / "database" / "skinai.db"

    SECRET_KEY: str = os.getenv("FLASK_SECRET_KEY", "").strip() or secrets.token_hex(32)
    DEBUG: bool = _get_bool("FLASK_DEBUG", default=False)
    HOST: str = os.getenv("FLASK_HOST", "127.0.0.1").strip() or "127.0.0.1"
    PORT: int = _get_int("PORT", default=_get_int("FLASK_PORT", default=5000, minimum=1024), minimum=1024)
    TRUST_PROXY: bool = _get_bool("TRUST_PROXY", default=False)

    # Yayınlama / SEO ayarları (canlı alan adı alındığında .env veya panelde tanımlanır)
    SITE_URL: str = os.getenv("SITE_URL", "").strip().rstrip("/")
    GOOGLE_SITE_VERIFICATION: str = os.getenv("GOOGLE_SITE_VERIFICATION", "").strip()

    # İstek boyutu ve güvenlik sınırları
    MAX_CONTENT_LENGTH: int = 64 * 1024  # 64 KB
    JSON_AS_ASCII: bool = False
    SESSION_COOKIE_HTTPONLY: bool = True
    SESSION_COOKIE_SAMESITE: str = "Lax"

    # Gemini API ayarları (asla istemciye gönderilmez)
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "").strip()
    GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip() or "gemini-3.5-flash-lite"
    GEMINI_TIMEOUT_SECONDS: int = _get_int("GEMINI_TIMEOUT_SECONDS", default=35, minimum=10)

    # Hız sınırlama (Rate Limit)
    AI_RATE_LIMIT_PER_MINUTE: int = _get_int("AI_RATE_LIMIT_PER_MINUTE", default=10, minimum=1)
    AI_RATE_LIMIT_PER_HOUR: int = _get_int("AI_RATE_LIMIT_PER_HOUR", default=60, minimum=5)
    API_RATE_LIMIT_PER_MINUTE: int = _get_int("API_RATE_LIMIT_PER_MINUTE", default=90, minimum=10)

    # Kullanıcı girdi doğrulama sınırları
    MAX_QUESTION_LENGTH: int = 1500
    MIN_QUESTION_LENGTH: int = 3
    MAX_HISTORY_MESSAGES: int = 10
    MAX_INGREDIENT_TEXT_LENGTH: int = 4000
    MIN_INGREDIENT_TEXT_LENGTH: int = 3
    MAX_INGREDIENT_ITEMS: int = 120

    @classmethod
    def gemini_ready(cls) -> bool:
        """Güncel ortam veya yapılandırmadan Gemini API anahtarının hazır olup olmadığını kontrol eder."""
        live_key = os.getenv("GEMINI_API_KEY", "").strip() or cls.GEMINI_API_KEY
        return is_api_key_configured(live_key)

    @classmethod
    def get_gemini_api_key(cls) -> str:
        """Güncel Gemini API anahtarını döndürür (sadece backend içinde kullanılmalıdır)."""
        return os.getenv("GEMINI_API_KEY", "").strip() or cls.GEMINI_API_KEY

    @classmethod
    def get_gemini_model(cls) -> str:
        """Güncel Gemini model adını döndürür."""
        return os.getenv("GEMINI_MODEL", "").strip() or cls.GEMINI_MODEL
