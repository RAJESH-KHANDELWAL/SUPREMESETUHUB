"""Entry point for the Global Python Ecosystem.

This module exposes local Python helpers only. It does not load secrets,
create provider clients, or make network calls.
"""
from .GlobalAlgorithmKernel import GlobalAlgorithmKernel
from .google_py_ecosystem.manager import GooglePythonEcosystemManager

__all__ = ["GlobalAlgorithmKernel", "GooglePythonEcosystemManager"]
