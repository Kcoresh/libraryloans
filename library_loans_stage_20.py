# === Stage 20: Смена статуса ===
# Project: LibraryLoans
from datetime import datetime

ALLOWED_TRANSITIONS = {
    "available": {"borrowed": "Выдана в библиотеку"},
    "borrowed": {"returned": "Возвращена в библиотеку"},
}

VALID_STATUSES = set(ALLOWED_TRANSITIONS.keys()) | {"returned"}


def change_book_status(book, new_status, reason):
    current = book["status"]
    if current not in VALID_STATUSES:
        raise ValueError(f"Недопустимый текущий статус: {current!r}")
    if new_status not in ALLOWED_TRANSITIONS.get(current, {}):
        raise ValueError(
            f"Запрещённый переход из {current!r} в {new_status!r}"
        )
    book["status"] = new_status
    book["last_status_change"] = datetime.now()
    book["status_history"].append({"status": new_status, "reason": reason})
    return book


class Book:
    def __init__(self, title, author, genre):
        self.title = title
        self.author = author
        self.genre = genre
        self.status = "available"
        self.borrowers = []
        self.return_due_date = None
        self.last_status_change = None
        self.status_history = []

    def change_status(self, new_status, reason):
        return change_book_status(self, new_status, reason)

    def __repr__(self):
        return (
            f"Book(title={self.title!r}, author={self.author!r}, "
            f"genre={self.genre!r}, status={self.status!r})"
        )


if __name__ == "__main__":
    novel = Book("Полуночный экспресс", "Пауль Макюй", "Фэнтези")
    print(novel)

    novel.change_status("borrowed", "Даниэль взял на выходные")
    print(novel)
    print(novel.status_history)

    try:
        novel.change_status("returned", "Сразу вернул")
    except ValueError as exc:
        print("Ошибка:", exc)

    novel.change_status("returned", "Возвращена вовремя")
    print(novel)
    print(novel.status_history)
