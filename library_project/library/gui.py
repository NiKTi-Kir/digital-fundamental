"""
gui.py
Графический интерфейс для проекта «Библиотека» на tkinter.
Все числа и строки вынесены в constants.py.
"""

import tkinter as tk
from tkinter import ttk, messagebox

from .book import Book              # ← точка
from .manager import Library        # ← было .library, стало .manager
from .user import User              # ← точка
from .constants import Constants    # ← точка

class LibraryApp:
    """Главный класс приложения — GUI библиотеки."""

    def __init__(self, root: tk.Tk, config: Constants = None):
        self.root = root
        self.C = config if config is not None else Constants

        self.root.title(self.C.WINDOW_TITLE)
        self.root.geometry(f"{self.C.WINDOW_WIDTH}x{self.C.WINDOW_HEIGHT}")
        self.root.minsize(self.C.WINDOW_MIN_WIDTH, self.C.WINDOW_MIN_HEIGHT)

        # Модель данных
        self.library = Library()
        self.users: dict[str, User] = {}
        self.current_user: User | None = None

        # Начальные книги
        self._load_demo_books()

        # Интерфейс
        self._build_ui()
        self._refresh_catalog()

    # ================== Инициализация данных ==================
    def _load_demo_books(self) -> None:
        for title, author, year in self.C.DEMO_BOOKS:
            self.library.add_book(Book(title, author, year))

    # ================== Построение UI ==================
    def _build_ui(self) -> None:
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True,
                           padx=self.C.PAD_X, pady=self.C.PAD_Y)

        self._build_catalog_tab()
        self._build_management_tab()
        self._build_search_tab()
        self._build_user_tab()

        # Статусная строка
        self.status_var = tk.StringVar(value=self.C.STATUS_READY)
        status_bar = ttk.Label(
            self.root, textvariable=self.status_var,
            relief=tk.SUNKEN, anchor=tk.W
        )
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    # ---------- Вкладка 1: Каталог ----------
    def _build_catalog_tab(self) -> None:
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=self.C.TAB_CATALOG)

        self.catalog_label = ttk.Label(
            tab, text=self.C.MSG_CATALOG_HEADER.format(count=0),
            font=self.C.FONT_HEADER
        )
        self.catalog_label.pack(pady=self.C.PAD_Y_SMALL)

        columns = (self.C.COL_ID_TITLE, self.C.COL_ID_AUTHOR,
                   self.C.COL_ID_YEAR, self.C.COL_ID_STATUS)
        self.tree = ttk.Treeview(tab, columns=columns, show="headings",
                                 height=self.C.TREEVIEW_HEIGHT_LARGE)

        self.tree.heading(self.C.COL_ID_TITLE, text=self.C.COL_TITLE)
        self.tree.heading(self.C.COL_ID_AUTHOR, text=self.C.COL_AUTHOR)
        self.tree.heading(self.C.COL_ID_YEAR, text=self.C.COL_YEAR)
        self.tree.heading(self.C.COL_ID_STATUS, text=self.C.COL_STATUS)

        self.tree.column(self.C.COL_ID_TITLE, width=self.C.COL_TITLE_WIDTH)
        self.tree.column(self.C.COL_ID_AUTHOR, width=self.C.COL_AUTHOR_WIDTH)
        self.tree.column(self.C.COL_ID_YEAR, width=self.C.COL_YEAR_WIDTH)
        self.tree.column(self.C.COL_ID_STATUS, width=self.C.COL_STATUS_WIDTH)

        self.tree.pack(fill=tk.BOTH, expand=True,
                       padx=self.C.PAD_X, pady=self.C.PAD_Y_SMALL)

        ttk.Button(tab, text=self.C.BTN_REFRESH,
                   command=self._refresh_catalog).pack(pady=self.C.PAD_Y_SMALL)

    # ---------- Вкладка 2: Управление ----------
    def _build_management_tab(self) -> None:
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=self.C.TAB_MANAGEMENT)

        frame_add = ttk.LabelFrame(tab, text=self.C.LABEL_FRAME_ADD)
        frame_add.pack(fill=tk.X, padx=self.C.PAD_X, pady=self.C.PAD_Y)

        ttk.Label(frame_add, text=self.C.LABEL_TITLE).grid(
            row=0, column=0, padx=self.C.PAD_X_SMALL,
            pady=self.C.PAD_Y_SMALL, sticky=tk.W)
        self.entry_title = ttk.Entry(frame_add, width=self.C.ENTRY_WIDTH_LARGE)
        self.entry_title.grid(row=0, column=1, padx=self.C.PAD_X_SMALL,
                              pady=self.C.PAD_Y_SMALL)

        ttk.Label(frame_add, text=self.C.LABEL_AUTHOR).grid(
            row=1, column=0, padx=self.C.PAD_X_SMALL,
            pady=self.C.PAD_Y_SMALL, sticky=tk.W)
        self.entry_author = ttk.Entry(frame_add, width=self.C.ENTRY_WIDTH_LARGE)
        self.entry_author.grid(row=1, column=1, padx=self.C.PAD_X_SMALL,
                               pady=self.C.PAD_Y_SMALL)

        ttk.Label(frame_add, text=self.C.LABEL_YEAR).grid(
            row=2, column=0, padx=self.C.PAD_X_SMALL,
            pady=self.C.PAD_Y_SMALL, sticky=tk.W)
        self.entry_year = ttk.Entry(frame_add, width=self.C.ENTRY_WIDTH_LARGE)
        self.entry_year.grid(row=2, column=1, padx=self.C.PAD_X_SMALL,
                             pady=self.C.PAD_Y_SMALL)

        ttk.Button(frame_add, text=self.C.BTN_ADD,
                   command=self._add_book).grid(
            row=3, column=0, columnspan=2, pady=self.C.PAD_Y)

        frame_del = ttk.LabelFrame(tab, text=self.C.LABEL_FRAME_DEL)
        frame_del.pack(fill=tk.X, padx=self.C.PAD_X, pady=self.C.PAD_Y)

        ttk.Button(frame_del, text=self.C.BTN_REMOVE,
                   command=self._remove_selected_book).pack(pady=self.C.PAD_Y)

    # ---------- Вкладка 3: Поиск ----------
    def _build_search_tab(self) -> None:
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=self.C.TAB_SEARCH)

        frame = ttk.Frame(tab)
        frame.pack(fill=tk.X, padx=self.C.PAD_X, pady=self.C.PAD_Y)

        ttk.Label(frame, text=self.C.LABEL_QUERY).grid(
            row=0, column=0, padx=self.C.PAD_X_SMALL, pady=self.C.PAD_Y_SMALL)
        self.search_entry = ttk.Entry(frame, width=self.C.ENTRY_WIDTH_LARGE)
        self.search_entry.grid(row=0, column=1, padx=self.C.PAD_X_SMALL,
                               pady=self.C.PAD_Y_SMALL)

        ttk.Button(frame, text=self.C.BTN_SEARCH_TITLE,
                   command=lambda: self._search(by="title")).grid(
            row=0, column=2, padx=self.C.PAD_X_SMALL)
        ttk.Button(frame, text=self.C.BTN_SEARCH_AUTHOR,
                   command=lambda: self._search(by="author")).grid(
            row=0, column=3, padx=self.C.PAD_X_SMALL)

        columns = (self.C.COL_ID_TITLE, self.C.COL_ID_AUTHOR,
                   self.C.COL_ID_YEAR, self.C.COL_ID_STATUS)
        self.search_tree = ttk.Treeview(tab, columns=columns, show="headings",
                                        height=self.C.TREEVIEW_HEIGHT_LARGE)

        self.search_tree.heading(self.C.COL_ID_TITLE, text=self.C.COL_TITLE)
        self.search_tree.heading(self.C.COL_ID_AUTHOR, text=self.C.COL_AUTHOR)
        self.search_tree.heading(self.C.COL_ID_YEAR, text=self.C.COL_YEAR)
        self.search_tree.heading(self.C.COL_ID_STATUS, text=self.C.COL_STATUS)

        self.search_tree.column(self.C.COL_ID_TITLE, width=self.C.COL_TITLE_WIDTH)
        self.search_tree.column(self.C.COL_ID_AUTHOR, width=self.C.COL_AUTHOR_WIDTH)
        self.search_tree.column(self.C.COL_ID_YEAR, width=self.C.COL_YEAR_WIDTH)
        self.search_tree.column(self.C.COL_ID_STATUS, width=self.C.COL_STATUS_WIDTH)

        self.search_tree.pack(fill=tk.BOTH, expand=True,
                              padx=self.C.PAD_X, pady=self.C.PAD_Y_SMALL)

    # ---------- Вкладка 4: Пользователь ----------
    def _build_user_tab(self) -> None:
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=self.C.TAB_USER)

        frame_user = ttk.LabelFrame(tab, text=self.C.LABEL_FRAME_USER)
        frame_user.pack(fill=tk.X, padx=self.C.PAD_X, pady=self.C.PAD_Y)

        ttk.Label(frame_user, text=self.C.LABEL_NAME).grid(
            row=0, column=0, padx=self.C.PAD_X_SMALL, pady=self.C.PAD_Y_SMALL)
        self.user_entry = ttk.Entry(frame_user, width=self.C.ENTRY_WIDTH_MEDIUM)
        self.user_entry.grid(row=0, column=1, padx=self.C.PAD_X_SMALL,
                             pady=self.C.PAD_Y_SMALL)

        ttk.Button(frame_user, text=self.C.BTN_LOGIN,
                   command=self._login_user).grid(
            row=0, column=2, padx=self.C.PAD_X_SMALL)

        self.user_label = ttk.Label(frame_user,
                                    text=self.C.LABEL_USER_NOT_SELECTED,
                                    foreground=self.C.COLOR_GRAY)
        self.user_label.grid(row=1, column=0, columnspan=3, pady=self.C.PAD_Y_SMALL)

        frame_actions = ttk.Frame(tab)
        frame_actions.pack(fill=tk.X, padx=self.C.PAD_X, pady=self.C.PAD_Y_SMALL)

        ttk.Button(frame_actions, text=self.C.BTN_BORROW,
                   command=self._borrow_selected).pack(
            side=tk.LEFT, padx=self.C.PAD_X_SMALL)
        ttk.Button(frame_actions, text=self.C.BTN_RETURN,
                   command=self._return_selected).pack(
            side=tk.LEFT, padx=self.C.PAD_X_SMALL)

        ttk.Label(tab, text=self.C.LABEL_USER_BOOKS).pack(pady=self.C.PAD_Y_SMALL)

        columns = (self.C.COL_ID_TITLE, self.C.COL_ID_AUTHOR, self.C.COL_ID_YEAR)
        self.user_tree = ttk.Treeview(tab, columns=columns, show="headings",
                                      height=self.C.TREEVIEW_HEIGHT_MEDIUM)

        self.user_tree.heading(self.C.COL_ID_TITLE, text=self.C.COL_TITLE)
        self.user_tree.heading(self.C.COL_ID_AUTHOR, text=self.C.COL_AUTHOR)
        self.user_tree.heading(self.C.COL_ID_YEAR, text=self.C.COL_YEAR)

        self.user_tree.column(self.C.COL_ID_TITLE, width=self.C.COL_USER_TITLE_WIDTH)
        self.user_tree.column(self.C.COL_ID_AUTHOR, width=self.C.COL_USER_AUTHOR_WIDTH)
        self.user_tree.column(self.C.COL_ID_YEAR, width=self.C.COL_YEAR_WIDTH)

        self.user_tree.pack(fill=tk.BOTH, expand=True,
                            padx=self.C.PAD_X, pady=self.C.PAD_Y_SMALL)

    # ================== Логика ==================
    def _refresh_catalog(self) -> None:
        for row in self.tree.get_children():
            self.tree.delete(row)

        books = sorted(self.library._books, key=lambda b: b.title.lower())
        for b in books:
            status = self.C.STATUS_AVAILABLE if b.is_available else self.C.STATUS_ISSUED
            self.tree.insert("", tk.END, iid=id(b), values=(
                b.title, b.author, b.year, status
            ))

        self.catalog_label.config(
            text=self.C.MSG_CATALOG_HEADER.format(count=self.library.total_books())
        )
        self.status_var.set(
            self.C.STATUS_CATALOG_COUNT.format(count=self.library.total_books())
        )

    def _add_book(self) -> None:
        title = self.entry_title.get().strip()
        author = self.entry_author.get().strip()
        year_str = self.entry_year.get().strip()

        if not title or not author or not year_str:
            messagebox.showwarning(self.C.DLG_WARNING_TITLE, self.C.DLG_FILL_ALL)
            return

        try:
            year = int(year_str)
        except ValueError:
            messagebox.showwarning(self.C.DLG_WARNING_TITLE, self.C.DLG_YEAR_NUMBER)
            return

        book = Book(title, author, year)
        if book in self.library._books:
            messagebox.showinfo(
                self.C.DLG_WARNING_TITLE,
                self.C.MSG_BOOK_ALREADY_EXISTS.format(
                    prefix="", title=title).strip()
            )
            return

        self.library.add_book(book)
        self.entry_title.delete(0, tk.END)
        self.entry_author.delete(0, tk.END)
        self.entry_year.delete(0, tk.END)
        self._refresh_catalog()
        messagebox.showinfo(self.C.DLG_INFO_TITLE,
                            self.C.DLG_BOOK_ADDED.format(title=title))

    def _remove_selected_book(self) -> None:
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning(self.C.DLG_ERROR_TITLE, self.C.DLG_SELECT_BOOK)
            return

        book = self._find_book_by_iid(selected[0])
        if book is None:
            return

        if not book.is_available:
            messagebox.showwarning(self.C.DLG_ERROR_TITLE, self.C.DLG_CANNOT_REMOVE_ISSUED)
            return

        if messagebox.askyesno(self.C.DLG_CONFIRM_TITLE,
                               self.C.DLG_CONFIRM_REMOVE.format(title=book.title)):
            self.library.remove_book(book)
            self._refresh_catalog()

    def _search(self, by: str) -> None:
        query = self.search_entry.get().strip()
        if not query:
            messagebox.showwarning(self.C.DLG_ERROR_TITLE, self.C.DLG_ENTER_QUERY)
            return

        for row in self.search_tree.get_children():
            self.search_tree.delete(row)

        results = (self.library.search_by_title(query) if by == "title"
                   else self.library.search_by_author(query))

        if not results:
            messagebox.showinfo(self.C.DLG_SEARCH_TITLE, self.C.DLG_NOTHING_FOUND)
            return

        for b in results:
            status = self.C.STATUS_AVAILABLE if b.is_available else self.C.STATUS_ISSUED
            self.search_tree.insert("", tk.END, iid=id(b), values=(
                b.title, b.author, b.year, status
            ))
        self.status_var.set(self.C.STATUS_SEARCH_COUNT.format(count=len(results)))

    def _login_user(self) -> None:
        name = self.user_entry.get().strip()
        if not name:
            messagebox.showwarning(self.C.DLG_ERROR_TITLE, self.C.DLG_ENTER_NAME)
            return

        if name not in self.users:
            self.users[name] = User(name)
            self.status_var.set(self.C.STATUS_USER_CREATED.format(name=name))
        else:
            self.status_var.set(self.C.STATUS_USER_WELCOME.format(name=name))

        self.current_user = self.users[name]
        self.user_label.config(
            text=self.C.LABEL_USER_SELECTED.format(name=name),
            foreground=self.C.COLOR_BLUE
        )
        self._refresh_user_books()

    def _borrow_selected(self) -> None:
        if self.current_user is None:
            messagebox.showwarning(self.C.DLG_ERROR_TITLE, self.C.DLG_LOGIN_FIRST)
            return

        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning(self.C.DLG_ERROR_TITLE, self.C.DLG_SELECT_BOOK)
            return

        book = self._find_book_by_iid(selected[0])
        if book is None:
            return

        if not book.is_available:
            messagebox.showwarning(self.C.DLG_ERROR_TITLE, self.C.DLG_BOOK_ISSUED)
            return

        if self.current_user.borrow_book(self.library, book):
            self._refresh_catalog()
            self._refresh_user_books()

    def _return_selected(self) -> None:
        if self.current_user is None:
            messagebox.showwarning(self.C.DLG_ERROR_TITLE, self.C.DLG_LOGIN_FIRST)
            return

        selected = self.user_tree.selection()
        if not selected:
            messagebox.showwarning(self.C.DLG_ERROR_TITLE, self.C.DLG_SELECT_USER_BOOK)
            return

        iid = selected[0]
        book = None
        for b in self.current_user.reading_list:
            if str(id(b)) == iid:
                book = b
                break

        if book is None:
            return

        if self.current_user.return_book(self.library, book):
            self._refresh_catalog()
            self._refresh_user_books()

    def _refresh_user_books(self) -> None:
        for row in self.user_tree.get_children():
            self.user_tree.delete(row)

        if self.current_user is None:
            return

        for b in self.current_user.reading_list:
            self.user_tree.insert("", tk.END, iid=str(id(b)), values=(
                b.title, b.author, b.year
            ))

    def _find_book_by_iid(self, iid: str) -> Book | None:
        iid_int = int(iid)
        for b in self.library._books:
            if id(b) == iid_int:
                return b
        messagebox.showerror(self.C.DLG_ERROR_TITLE, self.C.DLG_BOOK_NOT_FOUND_REFRESH)
        return None


# ================== Точка входа ==================
def run_gui(config: Constants = None) -> None:
    """Запустить графический интерфейс."""
    root = tk.Tk()

    style = ttk.Style()
    try:
        style.theme_use(Constants.THEME_NAME)
    except tk.TclError:
        pass

    LibraryApp(root, config=config)
    root.mainloop()


if __name__ == "__main__":
    run_gui()