# === Stage 14: Быстрые фильтры ===
# Project: LibraryLoans
import datetime

TODAY = datetime.date.today()


def get_books_returned_today(books):
    return [book for book in books if book.get("return_date") == TODAY]


def get_books_due_this_week(books):
    start_of_week = TODAY - datetime.timedelta(days=TODAY.weekday())
    end_of_week = start_of_week + datetime.timedelta(days=6)
    return [
        book
        for book in books
        if book.get("return_date") and start_of_week <= book["return_date"] <= end_of_week
    ]


def get_overdue_books(books):
    return [book for book in books if book.get("return_date") and book["return_date"] < TODAY]
