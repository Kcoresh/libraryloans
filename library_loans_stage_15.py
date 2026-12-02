# === Stage 15: Поиск дубликатов ===
# Project: LibraryLoans
import re

def normalize_book(book):
    normalized = {
        "title": re.sub(r"\s+", " ", str(book.get("title", "")).strip().lower()),
        "author": re.sub(r"\s+", " ", str(book.get("author", "")).strip().lower()),
        "genre": re.sub(r"\s+", " ", str(book.get("genre", "")).strip().lower()),
        "status": str(book.get("status", "")).strip().lower(),
    }
    return normalized


def books_are_duplicates(book_a, book_b):
    norm_a = normalize_book(book_a)
    norm_b = normalize_book(book_b)
    return (
        norm_a["title"] == norm_b["title"]
        and norm_a["author"] == norm_b["author"]
        and norm_a["genre"] == norm_b["genre"]
        and norm_a["status"] == norm_b["status"]
    )


def find_duplicate_books(books):
    duplicates = []
    for i in range(len(books)):
        for j in range(i + 1, len(books)):
            if books_are_duplicates(books[i], books[j]):
                duplicates.append((i, j))
    return duplicates


def group_duplicate_books(books):
    normalized = {id(book): normalize_book(book) for book in books}
    groups = {}
    for i in range(len(books)):
        key = normalized[id(books[i])]
        if key not in groups:
            groups[key] = []
        groups[key].append(i)
    return [group for group in groups.values() if len(group) > 1]
