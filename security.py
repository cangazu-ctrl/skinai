"""Girdi doğrulama, gizlilik, hata maskeleme ve hız sınırlama (rate limiting) modülü."""

from __future__ import annotations

import re
import threading
import time
from collections import deque
from functools import wraps
from typing import Any, Callable

from flask import current_app, jsonify, request

# Kontrol karakterlerini temizler (satır sonu ve sekme hariç).
_CONTROL_CHARS_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
# Google API anahtarı kalıplarını hata mesajlarından gizler.
_API_KEY_LEAK_RE = re.compile(r"(?:AIza|AQ\.)[0-9A-Za-z\-_]{16,}")
_BEARER_LEAK_RE = re.compile(r"(key|token|api[_-]?key)\s*[:=]\s*[^\s,;\"']+", re.IGNORECASE)
_INCI_SPLIT_RE = re.compile(r"[,;\n•|]+")

ALLOWED_SKIN_TYPES = {
    "belirtilmedi": "Belirtilmedi",
    "normal": "Normal",
    "kuru": "Kuru",
    "yagli": "Yağlı",
    "karma": "Karma",
    "hassas": "Hassas",
    "akneye_egilimli": "Akneye Eğilimli",
}

ALLOWED_ROUTINE_TIMES = {
    "genel": "Genel bilgilendirme",
    "sabah": "Sabah rutini",
    "aksam": "Akşam rutini",
}


class ValidationError(ValueError):
    """Kullanıcı girdisi doğrulama kurallarına uymadığında fırlatılır."""


def sanitize_text(value: Any, *, allow_newlines: bool = True) -> str:
    """Metni güvenli hâle getirir: tip kontrolü yapar ve kontrol karakterlerini temizler."""
    if not isinstance(value, str):
        raise ValidationError("Lütfen geçerli bir metin girin.")
    cleaned = _CONTROL_CHARS_RE.sub("", value)
    if not allow_newlines:
        cleaned = cleaned.replace("\r", " ").replace("\n", " ")
    cleaned = cleaned.replace("\r\n", "\n").replace("\r", "\n")
    # Çok fazla ardışık boş satırı sınırla.
    if allow_newlines:
        cleaned = re.sub(r"\n{4,}", "\n\n\n", cleaned)
    return cleaned.strip()


def mask_secrets(text: str, secret_key: str = "") -> str:
    """Hata mesajları içinde yanlışlıkla oluşabilecek API anahtarı sızıntılarını temizler."""
    safe = text or ""
    if secret_key and len(secret_key) >= 8:
        safe = safe.replace(secret_key, "[GİZLENDİ]")
    safe = _API_KEY_LEAK_RE.sub("[API_ANAHTARI_GİZLENDİ]", safe)
    safe = _BEARER_LEAK_RE.sub(r"\1=[GİZLENDİ]", safe)
    return safe


def validate_assistant_payload(
    payload: Any,
    *,
    min_len: int,
    max_len: int,
    max_history: int,
) -> dict[str, Any]:
    """Yapay zekâ asistanı isteğini doğrular ve normalize eder."""
    if not isinstance(payload, dict):
        raise ValidationError("Geçersiz istek formatı. Lütfen JSON veri gönderin.")

    message = sanitize_text(payload.get("message", ""))
    if len(message) < min_len:
        raise ValidationError(f"Lütfen en az {min_len} karakterlik bir soru yazın.")
    if len(message) > max_len:
        raise ValidationError(f"Sorunuz en fazla {max_len} karakter olabilir.")

    skin_type_key = sanitize_text(str(payload.get("skin_type", "belirtilmedi")), allow_newlines=False).lower()
    if skin_type_key not in ALLOWED_SKIN_TYPES:
        skin_type_key = "belirtilmedi"

    routine_key = sanitize_text(str(payload.get("routine_time", "genel")), allow_newlines=False).lower()
    if routine_key not in ALLOWED_ROUTINE_TIMES:
        routine_key = "genel"

    raw_history = payload.get("history", [])
    clean_history: list[dict[str, str]] = []
    if isinstance(raw_history, list):
        for item in raw_history[-max_history:]:
            if not isinstance(item, dict):
                continue
            role = item.get("role")
            if role not in {"user", "assistant"}:
                continue
            raw_content = item.get("content", "")
            if not isinstance(raw_content, str):
                continue
            content = sanitize_text(raw_content)[:max_len]
            if content:
                clean_history.append({"role": role, "content": content})

    return {
        "message": message,
        "skin_type": skin_type_key,
        "skin_type_label": ALLOWED_SKIN_TYPES[skin_type_key],
        "routine_time": routine_key,
        "routine_time_label": ALLOWED_ROUTINE_TIMES[routine_key],
        "history": clean_history,
    }


def parse_inci_list(raw_text: str, max_items: int = 120) -> list[str]:
    """Yapıştırılan kozmetik içerik listesini temiz parçalara böler."""
    # 'İçindekiler:', 'Ingredients:' gibi yaygın başlıkları çıkar.
    cleaned = re.sub(
        r"^\s*(i̇çindekiler|içindekiler|ingredients?|inci)\s*[:\-]\s*",
        "",
        raw_text,
        flags=re.IGNORECASE,
    )
    parts = [re.sub(r"\s+", " ", part).strip(" .:-*•\t") for part in _INCI_SPLIT_RE.split(cleaned)]
    unique_items: list[str] = []
    seen: set[str] = set()
    for part in parts:
        if not part or len(part) < 2:
            continue
        if len(part) > 120:
            part = part[:120].strip()
        key = part.lower()
        if key in seen:
            continue
        seen.add(key)
        unique_items.append(part)
        if len(unique_items) >= max_items:
            break
    return unique_items


def validate_analysis_payload(
    payload: Any,
    *,
    min_len: int,
    max_len: int,
    max_items: int,
) -> dict[str, Any]:
    """İçerik analizi isteğini doğrular."""
    if not isinstance(payload, dict):
        raise ValidationError("Geçersiz istek formatı. Lütfen JSON veri gönderin.")

    ingredients_text = sanitize_text(payload.get("ingredients_text", ""))
    if len(ingredients_text) < min_len:
        raise ValidationError("Lütfen analiz için bir ürün içerik listesi (INCI) yapıştırın.")
    if len(ingredients_text) > max_len:
        raise ValidationError(f"İçerik listesi en fazla {max_len} karakter olabilir.")

    items = parse_inci_list(ingredients_text, max_items=max_items)
    if not items:
        raise ValidationError("Geçerli bir kozmetik bileşen adı bulunamadı. Maddeleri virgülle ayırarak girin.")

    # İsteğe bağlı ürün adı veya tür ipucu
    product_hint_raw = payload.get("product_name", "")
    product_name = ""
    if isinstance(product_hint_raw, str) and product_hint_raw.strip():
        product_name = sanitize_text(product_hint_raw, allow_newlines=False)[:120]

    # İsteğe bağlı ürün iddia kontrolü alanı (kullanıcı pazarlama iddiasını doğrulamak isterse)
    claim_raw = payload.get("marketing_claim", "")
    marketing_claim = ""
    if isinstance(claim_raw, str) and claim_raw.strip():
        marketing_claim = sanitize_text(claim_raw, allow_newlines=False)[:300]

    return {
        "ingredients_text": ", ".join(items),
        "ingredients_items": items,
        "product_name": product_name,
        "marketing_claim": marketing_claim,
    }


def validate_search_query(raw_query: Any, max_len: int = 80) -> str:
    """Arama kutusu girdisini güvenli uzunlukta temizler."""
    if not isinstance(raw_query, str):
        return ""
    return sanitize_text(raw_query, allow_newlines=False)[:max_len]


def get_client_ip() -> str:
    """Yerel sunucu ve ters vekil (proxy) için istemci IP bilgisini güvenli biçimde döndürür."""
    return request.remote_addr or "local"


class SlidingWindowRateLimiter:
    """Harici veritabanı gerektirmeyen, iş parçacığı güvenli kayan pencere hız sınırlayıcı."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._buckets: dict[str, deque[float]] = {}
        self._last_cleanup = time.monotonic()

    def check(self, key: str, limit: int, window_seconds: int) -> tuple[bool, int]:
        """İsteğe izin verilip verilmeyeceğini ve bekleme süresini (saniye) döndürür."""
        now = time.monotonic()
        cutoff = now - window_seconds

        with self._lock:
            # Bellek büyümesini önlemek için periyodik temizlik.
            if now - self._last_cleanup > 300:
                self._cleanup(now)

            bucket = self._buckets.setdefault(key, deque())
            while bucket and bucket[0] <= cutoff:
                bucket.popleft()

            if len(bucket) >= limit:
                retry_after = max(1, int(window_seconds - (now - bucket[0])) + 1)
                return False, retry_after

            bucket.append(now)
            return True, 0

    def _cleanup(self, now: float) -> None:
        stale_keys = [k for k, v in self._buckets.items() if not v or (now - v[-1]) > 7200]
        for k in stale_keys:
            self._buckets.pop(k, None)
        self._last_cleanup = now


rate_limiter = SlidingWindowRateLimiter()


def apply_rate_limit(scope: str, limit_config_key: str, window_seconds: int, *, second_limit_key: str | None = None, second_window: int = 3600) -> Callable:
    """Flask uç noktaları için hız sınırlama dekoratörü."""

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            ip = get_client_ip()
            limit_val = int(current_app.config.get(limit_config_key, 10))
            allowed, retry_after = rate_limiter.check(f"{scope}:{window_seconds}:{ip}", limit_val, window_seconds)
            if not allowed:
                response = jsonify(
                    {
                        "error": (
                            "Çok fazla istek gönderdiniz. Güvenlik ve kota koruması nedeniyle "
                            f"lütfen {retry_after} saniye bekleyip tekrar deneyin."
                        ),
                        "code": "rate_limit_exceeded",
                        "retry_after": retry_after,
                    }
                )
                response.status_code = 429
                response.headers["Retry-After"] = str(retry_after)
                return response

            if second_limit_key:
                second_limit_val = int(current_app.config.get(second_limit_key, 60))
                allowed2, retry2 = rate_limiter.check(
                    f"{scope}:{second_window}:{ip}", second_limit_val, second_window
                )
                if not allowed2:
                    response = jsonify(
                        {
                            "error": (
                                "Saatlik istek sınırına ulaşıldı. Lütfen biraz bekleyip "
                                "daha sonra yeniden deneyin."
                            ),
                            "code": "rate_limit_exceeded",
                            "retry_after": retry2,
                        }
                    )
                    response.status_code = 429
                    response.headers["Retry-After"] = str(retry2)
                    return response

            return func(*args, **kwargs)

        return wrapper

    return decorator
