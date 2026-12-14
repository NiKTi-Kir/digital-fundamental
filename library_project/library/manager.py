"""
Модуль manager.py
Класс Library — управление коллекцией книг.
"""
from __future__ import annotations
from typing import List, Optional

from .book import Book              # ← точка, без "library."
from .constants import Constants    # ← точка, без "library."


class Library:
    """Класс библиотеки, хранящей книги."""

    def __init__(self):
        self._books: List[Book] = []

    def add_book(self, book: Book) -> None:
        if book not in self._books:
            self._books.append(book)
            print(Constants.MSG_BOOK_ADDED.format(
                prefix=Constants.PREFIX_LIBRARY,
                title=book.title,
            ))
        else:
            print(Constants.MSG_BOOK_ALREADY_EXISTS.format(
                prefix=Constants.PREFIX_LIBRARY,
                title=book.title,
            ))

    def remove_book(self, book: Book) -> None:
        try:
            self._books.remove(book)
            print(Constants.MSG_BOOK_REMOVED.format(
                prefix=Constants.PREFIX_LIBRARY,
                title=book.title,
            ))
        except ValueError:
            print(Constants.MSG_BOOK_NOT_FOUND_IN_CATALOG.format(
                prefix=Constants.PREFIX_LIBRARY,
                title=book.title,
            ))

    def search_by_title(self, title: str) -> List[Book]:
        title_lower = title.lower()
        return [b for b in self._books if title_lower in b.title.lower()]

    def search_by_author(self, author: str) -> List[Book]:
        author_lower = author.lower()
        return [b for b in self._books if author_lower in b.author.lower()]

    def sort_by_year(self, reverse: bool = False) -> List[Book]:
        self._books.sort(key=lambda b: b.year, reverse=reverse)
        return self._books

    def sort_by_title(self, reverse: bool = False) -> List[Book]:
        self._books.sort(key=lambda b: b.title.lower(), reverse=reverse)
        return self._books

    def sort_by_author(self, reverse: bool = False) -> List[Book]:
        self._books.sort(key=lambda b: b.author.lower(), reverse=reverse)
        return self._books

    def total_books(self) -> int:
        return len(self._books)

    def is_available(self, book: Book) -> bool:
        if book in self._books:
            return book.is_available
        return False

    def find_available(self, title: str) -> Optional[Book]:
        for b in self._books:
            if b.title.lower() == title.lower() and b.is_available:
                return b
        return None

    def display_all(self) -> None:
        if not self._books:
            print(Constants.MSG_CATALOG_EMPTY.format(prefix=Constants.PREFIX_LIBRARY))
            return
        print(Constants.MSG_CATALOG_HEADER.format(count=self.total_books()))
        for i, b in enumerate(self._books, 1):
            print(f"  {i}. {b}")


if __name__ == "__main__":
    lib = Library()
    b1 = Book("Война и мир", "Лев Толстой", 1869)
    b2 = Book("Анна Каренина", "Лев Толстой", 1877)
    lib.add_book(b1)
    lib.add_book(b2)
    lib.display_all()
    print(f"Найдено по 'Толстой': {len(lib.search_by_author('Толстой'))}")