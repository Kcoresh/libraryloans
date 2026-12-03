# === Stage 16: Слияние записей ===
# Project: LibraryLoans
from itertools import product


def combine_book(book_a, book_b):
    """Объединяет две записи «книга», выбирая победителя для каждого поля.

    Поля: название, автор, жанр, статус.
    Победитель определяется по приоритету:
    - статус: активная книга (True) побеждает неактивную (False);
    - остальные: по строковому ключу (напр., название, автор, жанр),
      при равенстве ключей побеждает запись, пришедшая первой.

    Каждая запись должна представлять собой словарь или объект с атрибутами
    title, author, genre, status.
    """
    def as_dict(record):
        if isinstance(record, dict):
            return record
        return {
            "title": getattr(record, "title"),
            "author": getattr(record, "author"),
            "genre": getattr(record, "genre"),
            "status": getattr(record, "status"),
        }

    def status_key(status):
        # активная книга (True) имеет приоритет над неактивной (False)
        return (0, status) if status else (1, False)

    def field_key(field):
        # для текстовых полей: по значению, затем по порядку прихода (False < True)
        return (record[field], field == "status")

    a, b = as_dict(book_a), as_dict(book_b)

    title_w = field_key("title")[0] >= field_key("title")[1]
    author_w = field_key("author")[0] >= field_key("author")[1]
    genre_w = field_key("genre")[0] >= field_key("genre")[1]
    status_w = status_key(a["status"]) <= status_key(b["status"])

    return {
        "title": a["title"] if title_w else b["title"],
        "author": a["author"] if author_w else b["author"],
        "genre": a["genre"] if genre_w else b["genre"],
        "status": a["status"] if status_w else b["status"],
    }


def combine_books(books):
    """Последовательно объединяет список книг попарно.

    Возвращает объединённую запись из списка books.
    """
    winner = books[0]
    for other in books[1:]:
        winner = combine_book(winner, other)
    return winner


if __name__ == "__main__":
    book_a = {
        "title": "Война и мир",
        "author": "Толстой",
        "genre": "роман",
        "status": True,
    }
    book_b = {
        "title": "Мастер и Маргарита",
        "author": "Булгаков",
        "genre": "роман",
        "status": False,
    }

    result = combine_book(book_a, book_b)
    print(result)

    combined = combine_books([book_a, book_b])
    print(combined)
