# === Stage 24: Месячный отчёт ===
# Project: LibraryLoans
def generate_monthly_report(loans, current_month, previous_month=None):
    if previous_month is None:
        previous_month = (current_month.month if isinstance(current_month, datetime) else current_month) - 1
        if previous_month < 1:
            previous_month = 12
        if isinstance(current_month, datetime):
            previous_year = current_month.year - 1 if current_month.month == 1 else current_month.year
        else:
            previous_year = None
    else:
        previous_year = None

    current_year = current_month.year if isinstance(current_month, datetime) else current_month
    previous_year = previous_year if previous_year is not None else previous_month

    current_stats = summarize(loans, current_month, current_year)
    previous_stats = summarize(loans, previous_month, previous_year)

    return {
        "current_month": current_month,
        "previous_month": previous_month,
        "current": current_stats,
        "previous": previous_stats,
        "deltas": compare(current_stats, previous_stats),
    }


def summarize(loans, month, year):
    given_out = 0
    total_books = 0
    overdue = 0
    for loan in loans:
        total_books += 1
        if loan.status == "given":
            given_out += 1
            if loan.due_date is not None and loan.due_date < month_ymd(year, month, day=1):
                overdue += 1
    return {
        "total_books": total_books,
        "given_out": given_out,
        "returned": total_books - given_out,
        "overdue": overdue,
        "return_rate": safe_divide(given_out, total_books),
    }


def compare(current, previous):
    if previous is None:
        return {"change": "no_previous_data", "deltas": None}
    return {
        "given_out_change": current["given_out"] - previous["given_out"],
        "returned_change": current["returned"] - previous["returned"],
        "overdue_change": current["overdue"] - previous["overdue"],
        "given_out_delta_pct": safe_divide(current["given_out"] - previous["given_out"], previous["given_out"]),
        "overdue_delta_pct": safe_divide(current["overdue"] - previous["overdue"], previous["overdue"]),
    }


def month_ymd(year, month, day=1):
    return datetime(year, month, day)


def safe_divide(numerator, denominator):
    if denominator == 0:
        return 0.0
    return numerator / denominator
