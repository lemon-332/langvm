"""
LangVM - Universal Language Version Manager

A tool for managing multiple versions of programming languages.
"""

__version__ = "0.1.0"
__author__ = "LangVM Team"
__email__ = "team@langvm.dev"

from .core.manager import LanguageManager
from .core.config import Config

__all__ = ["LanguageManager", "Config"]
