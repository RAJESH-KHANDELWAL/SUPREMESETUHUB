"""Public package interface for the Google Gmail API adapter."""
from .service import (
    APIService,
    GmailAPIService,
    GmailConfigurationError,
    GmailNotConnectedError,
)

__all__ = [
    "APIService",
    "GmailAPIService",
    "GmailConfigurationError",
    "GmailNotConnectedError",
]
