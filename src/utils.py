"""
Utility helpers for validation and simple checks.
"""


def validate_inputs(topic: str, language: str) -> None:
    if not topic or not topic.strip():
        raise ValueError("Topic cannot be empty.")

    if not language or not language.strip():
        raise ValueError("Language cannot be empty.")


def normalize_language(language: str) -> str:
    """
    Basic normalization for language names.
    Example: 'english' -> 'English'
    """
    return language.strip().capitalize()
