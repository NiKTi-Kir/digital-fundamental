"""
constants.py
Класс Constants — все константы проекта в одном месте.
"""


class Constants:
    """Класс-контейнер для всех констант проекта."""

    # Статусы книги
    STATUS_AVAILABLE = "доступна"
    STATUS_ISSUED = "выдана"

    # Шаблоны сообщений о книге
    BOOK_INFO_TEMPLATE = "«{title}» — {author}, {year} г. [{status}]"

    # Префиксы сообщений (логи)
    PREFIX_LIBRARY = "[Библиотека]"
    PREFIX_USER = "[{user}]"

    # Сообщения библиотеки
    MSG_BOOK_ADDED = "{prefix} Добавлена: {title}"
    MSG_BOOK_ALREADY_EXISTS = "{prefix} Книга «{title}» уже есть в каталоге."
    MSG_BOOK_REMOVED = "{prefix} Удалена: {title}"
    MSG_BOOK_NOT_FOUND_IN_CATALOG = "{prefix} Книга «{title}» не найдена в каталоге."
    MSG_CATALOG_EMPTY = "{prefix} Каталог пуст."
    MSG_CATALOG_HEADER = "--- Каталог ({count} шт.) ---"

    # Сообщения пользователя
    MSG_NOT_IN_LIBRARY = "{prefix} Книги «{title}» нет в библиотеке."
    MSG_ALREADY_ISSUED = "{prefix} Книга «{title}» уже выдана кому-то."
    MSG_ALREADY_HAS_BOOK = "{prefix} У вас уже есть «{title}»."
    MSG_BORROWED = "{prefix} Взял(а) книгу: «{title}»"
    MSG_NOT_HAS_BOOK = "{prefix} У вас нет книги «{title}»."
    MSG_RETURNED = "{prefix} Вернул(а) книгу: «{title}»"
    MSG_READING_LIST_EMPTY = "{prefix} Сейчас на руках книг нет."
    MSG_READING_LIST_HEADER = "--- Книги у {user} ({count} шт.) ---"

    # Лимиты
    MAX_BOOKS_PER_USER = 10
    MAX_BORROW_LIMIT_REACHED = "{prefix} Достигнут лимит книг ({limit})."

    # Заголовки разделов поиска/сортировки
    HEADER_SEARCH_BY_TITLE = "--- Поиск по названию '{query}' ---"
    HEADER_SEARCH_BY_AUTHOR = "--- Поиск по автору '{query}' ---"
    HEADER_SORT_BY_YEAR = "--- Сортировка по году (от старых к новым) ---"

    # Заголовки для example.py
    MAIN_TITLE = "=" * 60 + "\nСИСТЕМА УПРАВЛЕНИЯ БИБЛИОТЕКОЙ\n" + "=" * 60
    MAIN_STEP_CREATE = "\n[1] Создание книг..."
    MAIN_STEP_ADD = "\n[2] Добавление книг в библиотеку..."
    MAIN_STEP_CATALOG = "\n[3] Вывод каталога..."
    MAIN_STEP_TOTAL = "\n[4] Общее число книг"
    MAIN_STEP_SEARCH_TITLE = "\n[5] Поиск по названию"
    MAIN_STEP_SEARCH_AUTHOR = "\n[6] Поиск по автору"
    MAIN_STEP_SORT = "\n[7] Сортировка по году"
    MAIN_STEP_AVAIL = "\n[8] Проверка доступности"
    MAIN_STEP_USER = "\n[9] Работа пользователя"
    MAIN_STEP_REMOVE = "\n[10] Удаление книги"
    MAIN_STEP_COMPARE = "\n[11] Сравнение книг"
    MAIN_FOOTER = "\n" + "=" * 60 + "\nРАБОТА ЗАВЕРШЕНА\n" + "=" * 60
    MAIN_CREATED_COUNT = "Создано {count} книг."

    # GUI: размеры окна
    WINDOW_TITLE = "Библиотека — система управления"
    WINDOW_WIDTH = 900
    WINDOW_HEIGHT = 600
    WINDOW_MIN_WIDTH = 800
    WINDOW_MIN_HEIGHT = 500

    # GUI: отступы
    PAD_X = 10
    PAD_Y = 10
    PAD_X_SMALL = 5
    PAD_Y_SMALL = 5

    # GUI: размеры полей ввода
    ENTRY_WIDTH_LARGE = 30
    ENTRY_WIDTH_MEDIUM = 20

    # GUI: размеры таблиц
    TREEVIEW_HEIGHT_LARGE = 15
    TREEVIEW_HEIGHT_MEDIUM = 10

    # GUI: ширины колонок таблиц
    COL_TITLE_WIDTH = 250
    COL_AUTHOR_WIDTH = 200
    COL_YEAR_WIDTH = 80
    COL_STATUS_WIDTH = 120
    COL_USER_TITLE_WIDTH = 300
    COL_USER_AUTHOR_WIDTH = 250

    # GUI: заголовки колонок
    COL_TITLE = "Название"
    COL_AUTHOR = "Автор"
    COL_YEAR = "Год"
    COL_STATUS = "Статус"

    # GUI: названия вкладок
    TAB_CATALOG = "📚 Каталог"
    TAB_MANAGEMENT = "➕ Управление"
    TAB_SEARCH = "🔍 Поиск"
    TAB_USER = "👤 Читатель"

    # GUI: надписи кнопок
    BTN_REFRESH = "🔄 Обновить каталог"
    BTN_ADD = "Добавить"
    BTN_REMOVE = "🗑 Удалить выбранную книгу"
    BTN_SEARCH_TITLE = "По названию"
    BTN_SEARCH_AUTHOR = "По автору"
    BTN_LOGIN = "Войти / Создать"
    BTN_BORROW = "📖 Взять выбранную книгу"
    BTN_RETURN = "📕 Вернуть выбранную книгу"

    # GUI: надписи полей
    LABEL_TITLE = "Название:"
    LABEL_AUTHOR = "Автор:"
    LABEL_YEAR = "Год:"
    LABEL_QUERY = "Запрос:"
    LABEL_NAME = "Имя:"
    LABEL_FRAME_ADD = "Добавить книгу"
    LABEL_FRAME_DEL = "Удалить книгу (выберите в каталоге)"
    LABEL_FRAME_USER = "Пользователь"
    LABEL_USER_BOOKS = "Книги на руках:"
    LABEL_USER_NOT_SELECTED = "Не выбран"
    LABEL_USER_SELECTED = "👤 Читатель: {name}"

    # GUI: сообщения диалогов
    DLG_ERROR_TITLE = "Ошибка"
    DLG_WARNING_TITLE = "Внимание"
    DLG_INFO_TITLE = "Успех"
    DLG_CONFIRM_TITLE = "Подтверждение"
    DLG_SEARCH_TITLE = "Поиск"

    DLG_FILL_ALL = "Заполните все поля!"
    DLG_YEAR_NUMBER = "Год должен быть числом!"
    DLG_BOOK_ADDED = "Книга «{title}» добавлена!"
    DLG_SELECT_BOOK = "Выберите книгу в каталоге!"
    DLG_CANNOT_REMOVE_ISSUED = "Нельзя удалить выданную книгу!"
    DLG_CONFIRM_REMOVE = "Удалить книгу «{title}»?"
    DLG_ENTER_QUERY = "Введите запрос!"
    DLG_NOTHING_FOUND = "Ничего не найдено"
    DLG_ENTER_NAME = "Введите имя!"
    DLG_LOGIN_FIRST = "Сначала войдите как читатель!"
    DLG_BOOK_ISSUED = "Книга уже выдана!"
    DLG_SELECT_USER_BOOK = "Выберите книгу в списке «на руках»!"
    DLG_BOOK_NOT_FOUND_REFRESH = "Книга не найдена. Обновите каталог."

    # GUI: статусная строка
    STATUS_READY = "Готово"
    STATUS_CATALOG_COUNT = "В каталоге {count} книг"
    STATUS_SEARCH_COUNT = "Найдено книг: {count}"
    STATUS_USER_CREATED = "Создан новый читатель: {name}"
    STATUS_USER_WELCOME = "Добро пожаловать, {name}!"

    # GUI: стили
    THEME_NAME = "clam"
    FONT_HEADER = ("Arial", 12, "bold")
    COLOR_GRAY = "gray"
    COLOR_BLUE = "blue"

    # GUI: имена колонок Treeview
    COL_ID_TITLE = "title"
    COL_ID_AUTHOR = "author"
    COL_ID_YEAR = "year"
    COL_ID_STATUS = "status"

    # Демонстрационные книги
    DEMO_BOOKS = (
        ("Война и мир", "Лев Толстой", 1869),
        ("Преступление и наказание", "Фёдор Достоевский", 1866),
        ("Анна Каренина", "Лев Толстой", 1877),
        ("Мастер и Маргарита", "Михаил Булгаков", 1967),
        ("Евгений Онегин", "Александр Пушкин", 1833),
    )

    def __init__(self, **overrides):
        for key in dir(self.__class__):
            if key.isupper():
                setattr(self, key, getattr(self.__class__, key))
        for key, value in overrides.items():
            if key.isupper():
                setattr(self, key, value)

    @classmethod
    def reset(cls, **overrides) -> None:
        for key, value in overrides.items():
            if key.isupper():
                setattr(cls, key, value)


if __name__ == "__main__":
    print("=== Тест класса Constants ===\n")

    print("1. Доступ через класс:")
    print(f"   STATUS_AVAILABLE = {Constants.STATUS_AVAILABLE}")
    print(f"   WINDOW_WIDTH = {Constants.WINDOW_WIDTH}")
    print(f"   MAX_BOOKS_PER_USER = {Constants.MAX_BOOKS_PER_USER}")

    print("\n2. Экземпляр с переопределениями:")
    cfg = Constants(WINDOW_WIDTH=1024, MAX_BOOKS_PER_USER=5)
    print(f"   cfg.WINDOW_WIDTH = {cfg.WINDOW_WIDTH}")
    print(f"   cfg.MAX_BOOKS_PER_USER = {cfg.MAX_BOOKS_PER_USER}")
    print(f"   Constants.WINDOW_WIDTH = {Constants.WINDOW_WIDTH} (не изменился)")

    print("\n3. Сброс class-level констант:")
    Constants.reset(MAX_BOOKS_PER_USER=20)
    print(f"   Constants.MAX_BOOKS_PER_USER = {Constants.MAX_BOOKS_PER_USER}")

    print("\n=== Тест завершён ===")