"""Stable manager facade for OCR/transcription intake and manual retyping."""
from .service import RetypingError, RetypingStore

__all__ = ["RetypingError", "RetypingStore"]
