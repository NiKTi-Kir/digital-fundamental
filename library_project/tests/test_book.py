"""
tests/test_book.py
Тесты для класса Book.
Запуск из корня проекта: python -m tests.test_book
"""
from library.book import Book


def test_book_creation():
    """Тест создания книги."""
    book = Book("Война и мир", "Лев Толстой", 1869)
    assert book.title == "Война и мир"
    assert book.author == "Лев Толстой"
    assert book.year == 1869
    assert book.is_available is True


def test_book_str():
    """Тест строкового представления."""
    book = Book("Война и мир", "Лев Толстой", 1869)
    result = str(book)
    assert "Война и мир" in result
    assert "Лев Толстой" in result
    assert "1869" in result
    assert "доступна" in result


def test_book_equality():
    """Тест сравнения книг."""
    b1 = Book("Война и мир", "Лев Толстой", 1869)
    b2 = Book("Война и мир", "Лев Толстой", 1869)
    b3 = Book("Анна Каренина", "Лев Толстой", 1877)

    assert b1 == b2
    assert b1 != b3


def test_book_comparison():
    """Тест сравнения по году."""
    b1 = Book("Война и мир", "Лев Толстой", 1869)
    b2 = Book("Анна Каренина", "Лев Толстой", 1877)

    assert b1 < b2
    assert b2 > b1


if __name__ == "__main__":
    test_book_creation()
    test_book_str()
    test_book_equality()
    test_book_comparison()
    print("✅ Все тесты пройдены!")
