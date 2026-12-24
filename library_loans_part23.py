# === Stage 23: Общая сводка ===
# Project: LibraryLoans
import statistics
from collections import Counter


def summarize_books(books):
    """Формирует сводку по всем книгам: общее количество,
    распределение по авторам и самые свежие записи о выдаче."""
    if not books:
        return {"total": 0, "by_author": {}, "recent_loans": []}

    total = len(books)
    by_author = Counter(book["author"] for book in books)
    by_author_sorted = dict(
        sorted(by_author.items(), key=lambda item: (-item[1], item[0]))
    )

    recent_loans = sorted(
        (loan for loan in books if loan.get("loaned")),
        key=lambda loan: loan["due_date"],
        reverse=True,
    )[:5]

    return {
        "total": total,
        "by_author": by_author_sorted,
        "recent_loans": recent_loans,
    }


def print_summary(books):
    """Выводит сводку по книгам в читаемом виде."""
    summary = summarize_books(books)

    print("Сводка по домашней библиотеке")
    print("=" * 40)
    print(f"Книг всего: {summary['total']}")

    print("\nРаспределение по авторам:")
    for author, count in summary["by_author"].items():
        print(f"  {author}: {count}")

    print("\nСамые свежие выдачи:")
    if summary["recent_loans"]:
        for loan in summary["recent_loans"]:
            print(f"  {loan['title']} -> {loan['borrower']}, до {loan['due_date']}")
    else:
        print("  Нет активных выдач")
