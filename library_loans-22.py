# === Stage 22: Просмотр истории ===
# Project: LibraryLoans
def format_book_record(book):
    if book is None:
        return None
    title = book.get("title", "Без названия")
    author = book.get("author", "Неизвестный")
    genre = book.get("genre", "Не указано")
    status = book.get("status", "в библиотеке")
    status_map = {
        "на выдаче": "📤 на выдаче",
        "выдана": "📖 выдана",
        "возвращена": "✅ возвращена",
        "в библиотеке": "📚 в библиотеке",
    }
    status_text = status_map.get(status, status)
    return f"{title}\nАвтор: {author}\nЖанр: {genre}\nСтатус: {status_text}"
