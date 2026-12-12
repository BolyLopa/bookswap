# === Stage 51: Настройки приложения ===
# Project: BookSwap
"""
bookswap/settings.py

Application configuration for BookSwap.
Defines the settings dictionary with default values and a validation
function that ensures every value matches the expected type.
"""

from __future__ import annotations

from typing import Any, Dict, Tuple


VALID_SETTINGS: Tuple[Tuple[str, type], ...] = (
    ("max_books_per_shelf", int),
    ("max_requests_per_user", int),
    ("default_loan_days", int),
    ("max_loan_days", int),
    ("currency_code", str),
    ("language", str),
    ("theme", str),
    ("enable_notifications", bool),
)


def get_default_settings() -> Dict[str, Any]:
    return {
        "max_books_per_shelf": 20,
        "max_requests_per_user": 5,
        "default_loan_days": 14,
        "max_loan_days": 60,
        "currency_code": "USD",
        "language": "en",
        "theme": "light",
        "enable_notifications": True,
    }


def validate_settings(settings: Dict[str, Any]) -> Dict[str, Any]:
    result: Dict[str, Any] = dict(settings)
    for key, expected_type in VALID_SETTINGS:
        if key not in result:
            result[key] = get_default_settings()[key]
        value = result[key]
        if not isinstance(value, expected_type):
            raise ValueError(
                f"Setting '{key}' must be of type {expected_type.__name__}, "
                f"got {type(value).__name__}"
            )
        if expected_type is bool:
            raise ValueError(f"Setting '{key}' must be a boolean")
    return result
