# === Stage 25: Скользящее среднее ===
# Project: LibraryLoans
import statistics

BOOK_NUMBER_FIELD = "rating"


def sliding_average(values, window):
    """Возвращает список скользящих средних по числовому показателю книги.

    window — размер скользящего окна (окон поменьше длины данных).
    """
    if window <= 0:
        raise ValueError("Размер окна должен быть положительным")
    if not values:
        return []
    return [statistics.mean(values[i:i + window]) for i in range(len(values) - window + 1)]


def add_book_metric(book, values, window=3):
    """Расширяет объект книги числовым показателем и считает скользящее среднее."""
    setattr(book, BOOK_NUMBER_FIELD, values[-1])
    return sliding_average(values, window)


class Book:
    def __init__(self, title, author, genre, status):
        self.title = title
        self.author = author
        self.genre = genre
        self.status = status
        self.rating = None
        self.rating_history = []

    def update_rating(self, value, window=3):
        self.rating_history.append(value)
        self.rating = add_book_metric(self, self.rating_history, window=window)
        return self.rating


if __name__ == "__main__":
    book = Book("Война и мир", "Толстой", "Роман", "на стеллаже")
    print("Базовая оценка:", book.update_rating(4.0))
    print("История:", book.update_rating(4.5, window=2))
    print("История:", book.update_rating(5.0, window=2))
    print("Текущая:", book.rating)
