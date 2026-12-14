"""
Модуль book.py
Класс Book — описание одной книги.
"""
from .constants import Constants   # ← точка, не "from constants"


class Book:
    """Класс, представляющий книгу."""

    def __init__(self, title: str, author: str, year: int):
        self.title = title
        self.author = author
        self.year = year
        self.is_available = True

    def display_info(self) -> str:
        status = Constants.STATUS_AVAILABLE if self.is_available else Constants.STATUS_ISSUED
        return Constants.BOOK_INFO_TEMPLATE.format(
            title=self.title,
            author=self.author,
            year=self.year,
            status=status,
        )

    def __str__(self) -> str:
        return self.display_info()

    def __repr__(self) -> str:
        return f"Book(title={self.title!r}, author={self.author!r}, year={self.year})"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Book):
            return False
        return (self.title, self.author, self.year) == (other.title, other.author, other.year)

    def __lt__(self, other) -> bool:
        if not isinstance(other, Book):
            return NotImplemented
        return self.year < other.year

    def __le__(self, other) -> bool:
        return self == other or self < other

    def __gt__(self, other) -> bool:
        return not self <= other

    def __ge__(self, other) -> bool:
        return not self < other


if __name__ == "__main__":
    b1 = Book("Война и мир", "Лев Толстой", 1869)
    b2 = Book("Анна Каренина", "Лев Толстой", 1877)
    print(b1)
    print(b2)
    print(f"b1 == b1: {b1 == b1}")
    print(f"b1 < b2: {b1 < b2}")