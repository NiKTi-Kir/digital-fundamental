"""
example/example.py
Пример использования пакета library.
Запуск из корня проекта: python -m example.example
"""
from library import Book, Library, User, Constants


if __name__ == "__main__":
    print(Constants.MAIN_TITLE)

    # Создание книг
    print(Constants.MAIN_STEP_CREATE)
    b1 = Book("Война и мир", "Лев Толстой", 1869)
    b2 = Book("Преступление и наказание", "Фёдор Достоевский", 1866)
    b3 = Book("Анна Каренина", "Лев Толстой", 1877)
    b4 = Book("Мастер и Маргарита", "Михаил Булгаков", 1967)
    b5 = Book("Евгений Онегин", "Александр Пушкин", 1833)
    print(Constants.MAIN_CREATED_COUNT.format(count=5))

    # Добавление в библиотеку
    print(Constants.MAIN_STEP_ADD)
    lib = Library()
    for book in (b1, b2, b3, b4, b5):
        lib.add_book(book)

    # Вывод каталога
    print(Constants.MAIN_STEP_CATALOG)
    lib.display_all()

    # Общее число книг
    print(Constants.MAIN_STEP_TOTAL)
    print(f"Общее число книг: {lib.total_books()}")

    # Поиск по названию
    print(Constants.MAIN_STEP_SEARCH_TITLE)
    print(Constants.HEADER_SEARCH_BY_TITLE.format(query="Анна"))
    for b in lib.search_by_title("Анна"):
        print(f"  {b}")

    # Поиск по автору
    print(Constants.MAIN_STEP_SEARCH_AUTHOR)
    print(Constants.HEADER_SEARCH_BY_AUTHOR.format(query="Толстой"))
    for b in lib.search_by_author("Толстой"):
        print(f"  {b}")

    # Сортировка по году
    print(Constants.MAIN_STEP_SORT)
    print(Constants.HEADER_SORT_BY_YEAR)
    for b in lib.sort_by_year():
        print(f"  {b}")

    # Проверка доступности
    print(Constants.MAIN_STEP_AVAIL)
    print(f"Доступна ли «Война и мир»? {lib.is_available(b1)}")

    # Работа пользователя
    print(Constants.MAIN_STEP_USER)
    user = User("Иван")
    user.borrow_book(lib, b1)
    user.borrow_book(lib, b4)
    user.display_reading_list()

    # Удаление книги
    print(Constants.MAIN_STEP_REMOVE)
    lib.remove_book(b5)
    print(f"Общее число книг после удаления: {lib.total_books()}")

    # Сравнение книг
    print(Constants.MAIN_STEP_COMPARE)
    print(f"{b1} == {b1}? {b1 == b1}")
    print(f"{b1} < b2 (по году)? {b1 < b2}")

    print(Constants.MAIN_FOOTER)