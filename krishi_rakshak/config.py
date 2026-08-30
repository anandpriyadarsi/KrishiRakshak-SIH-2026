"""Application configuration loaded from environment variables."""

from __future__ import annotations

import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def _positive_int(name: str, default: int) -> int:
    raw = os.getenv(name, str(default))
    try:
        value = int(raw)
    except ValueError as exc:
        raise RuntimeError(f"{name} must be an integer.") from exc
    if value <= 0:
        raise RuntimeError(f"{name} must be greater than zero.")
    return value


def _positive_float(name: str, default: float) -> float:
    raw = os.getenv(name, str(default))
    try:
        value = float(raw)
    except ValueError as exc:
        raise RuntimeError(f"{name} must be a number.") from exc
    if value <= 0:
        raise RuntimeError(f"{name} must be greater than zero.")
    return value


class Config:
    """Default configuration for local development and demos."""

    DATABASE = os.getenv(
        "KRISHI_DATABASE",
        str(PROJECT_ROOT / "instance" / "krishi_rakshak.db"),
    )
    MODEL_MODE = os.getenv("KRISHI_MODEL_MODE", "demo").strip().lower()
    MODEL_NAME = os.getenv(
        "KRISHI_MODEL_NAME",
        "linkanjarad/mobilenet_v2_1.0_224-plant-disease-identification",
    )
    MAX_IMAGE_MB = _positive_int("KRISHI_MAX_IMAGE_MB", 8)
    MAX_IMAGE_BYTES = MAX_IMAGE_MB * 1024 * 1024
    # Multipart requests add boundary/header bytes beyond the file itself.
    MAX_CONTENT_LENGTH = MAX_IMAGE_BYTES + 256 * 1024
    WEATHER_TIMEOUT_SECONDS = _positive_float("KRISHI_WEATHER_TIMEOUT_SECONDS", 5.0)
    HISTORY_LIMIT = _positive_int("KRISHI_HISTORY_LIMIT", 20)
    JSON_SORT_KEYS = False
