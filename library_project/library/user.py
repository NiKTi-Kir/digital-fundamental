"""
Модуль user.py
Класс User — читатель библиотеки.
"""
from __future__ import annotations
from typing import List

from .book import Book              # ← точка
from .manager import Library        # ← было .library, стало .manager
from .constants import Constants    # ← точка


class User:
    """Класс читателя, который может брать и возвращать книги."""

    def __init__(self, name: str):
        self.name = name
        self._reading_list: List[Book] = []

    def _prefix(self) -> str:
        return Constants.PREFIX_USER.format(user=self.name)

    def borrow_book(self, library: Library, book: Book) -> bool:
        prefix = self._prefix()

        if book not in library._books:
            print(Constants.MSG_NOT_IN_LIBRARY.format(prefix=prefix, title=book.title))
            return False

        if not book.is_available:
            print(Constants.MSG_ALREADY_ISSUED.format(prefix=prefix, title=book.title))
            return False

        if book in self._reading_list:
            print(Constants.MSG_ALREADY_HAS_BOOK.format(prefix=prefix, title=book.title))
            return False

        if len(self._reading_list) >= Constants.MAX_BOOKS_PER_USER:
            print(Constants.MAX_BORROW_LIMIT_REACHED.format(
                prefix=prefix,
                limit=Constants.MAX_BOOKS_PER_USER,
            ))
            return False

        book.is_available = False
        self._reading_list.append(book)
        print(Constants.MSG_BORROWED.format(prefix=prefix, title=book.title))
        return True

    def return_book(self, library: Library, book: Book) -> bool:
        prefix = self._prefix()

        if book not in self._reading_list:
            print(Constants.MSG_NOT_HAS_BOOK.format(prefix=prefix, title=book.title))
            return False

        book.is_available = True
        self._reading_list.remove(book)
        print(Constants.MSG_RETURNED.format(prefix=prefix, title=book.title))
        return True

    def display_reading_list(self) -> None:
        prefix = self._prefix()
        if not self._reading_list:
            print(Constants.MSG_READING_LIST_EMPTY.format(prefix=prefix))
            return
        print(Constants.MSG_READING_LIST_HEADER.format(
            user=self.name,
            count=len(self._reading_list),
        ))
        for i, b in enumerate(self._reading_list, 1):
            print(f"  {i}. {b}")

    @property
    def reading_list(self) -> List[Book]:
        return list(self._reading_list)


if __name__ == "__main__":
    lib = Library()
    b1 = Book("Война и мир", "Лев Толстой", 1869)
    lib.add_book(b1)

    user = User("Иван")
    user.borrow_book(lib, b1)
    user.display_reading_list()
    user.return_book(lib, b1)
    user.display_reading_list()