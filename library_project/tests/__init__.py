"""
Пакет library — система управления библиотекой.
"""

from .book import Book
from .manager import Library      # ← было .library, стало .manager
from .user import User
from .constants import Constants

__version__ = "1.0.0"
__author__ = "Wild-Magic-Sorcerer"

__all__ = [
    "Book",
    "Library",
    "User",
    "Constants",
]