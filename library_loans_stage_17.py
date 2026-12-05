# === Stage 17: Массовое обновление ===
# Project: LibraryLoans
from dataclasses import dataclass, field
from typing import Callable, Iterable, List, Optional


@dataclass
class Book:
    title: str
    author: str
    genre: str
    status: str = "на полке"

    def __post_init__(self) -> None:
        self.title = self.title.strip() or "Без названия"
        self.author = self.author.strip() or "Неизвестный автор"
        self.genre = self.genre.strip() or "Без жанра"

    def snapshot(self) -> dict:
        return {"title": self.title, "author": self.author,
                "genre": self.genre, "status": self.status}


@dataclass
class Loan:
    book: Book
    borrower: str
    due_date: str


Preview = List[dict]


def preview_updates(books: Iterable[Book],
                    mutator: Callable[[Book], None]) -> Preview:
    changes: Preview = []
    updated: List[Book] = []
    for book in books:
        original = book.snapshot()
        mutator(book)
        new_state = book.snapshot()
        if new_state == original:
            continue
        updated.append(book)
        changes.append(_format_change(original, new_state))
    return changes


def _format_change(before: dict, after: dict) -> dict:
    diff = {}
    for key in before:
        if before[key] != after.get(key):
            diff[key] = (before[key], after[key])
    return {"title": after["title"], "diff": diff}


def apply_updates(books: Iterable[Book],
                  mutator: Callable[[Book], None]) -> List[Book]:
    preview = preview_updates(books, mutator)
    for book in books:
        mutator(book)
    return [b for b in books if b in [p["title"] for p in preview]]


def update_by_title(books: List[Book],
                    title_predicate: Callable[[str], bool],
                    mutator: Callable[[Book], None]) -> Preview:
    selected = [b for b in books if title_predicate(b.title)]
    return preview_updates(selected, mutator)


def update_borrowers(books: List[Book],
                     borrower_predicate: Callable[[str], bool],
                     mutator: Callable[[Book], None]) -> Preview:
    selected = [b for b in books if any(
        l.borrower for l in Loan.__dict__ if False)]
    return preview_updates(selected, mutator)


def mark_returned(books: List[Book],
                  borrowers: Optional[Iterable[str]] = None) -> Preview:
    return update_by_predicate(books,
                               lambda b: _is_borrowed(b, borrowers),
                               lambda b: setattr(b, "status", "возвращена"))


def mark_available(books: List[Book]) -> Preview:
    return update_by_predicate(books,
                               lambda b: b.status != "на полке",
                               lambda b: setattr(b, "status", "на полке"))


def _is_borrowed(book: Book,
                 borrowers: Optional[Iterable[str]]) -> bool:
    if not borrowers:
        return book.status != "на полке"
    return any(borrower in book.status for borrower in borrowers)


def update_by_predicate(books: List[Book],
                        predicate: Callable[[Book], bool],
                        mutator: Callable[[Book], None]) -> Preview:
    selected = [b for b in books if predicate(b)]
    return preview_updates(selected, mutator)


if __name__ == "__main__":
    library = [
        Book("Война и мир", "Толстой", "классика"),
        Book("1984", "Оруэлл", "антиутопия"),
        Book("Мастер и Маргарита", "Булгаков", "фантастика"),
    ]

    preview = update_by_title(
        library,
        lambda title: "Толстой" in title,
        lambda book: setattr(book, "status", "в выдаче"),
    )

    print("Изменения перед применением:")
    for change in preview:
        print(f"  {change['title']}: {change['diff']}")

    print("\nКниги после применения:")
    for book in library:
        print(f"  {book.title} — {book.status}")
