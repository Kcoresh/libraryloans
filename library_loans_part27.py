# === Stage 27: Серии по дням ===
# Project: LibraryLoans
import collections


def group_consecutive_days(actions_by_day):
    """Разбивает список действий в дни на серии подряд идущих дней.

    actions_by_day — список кортежей (дата, действие), где дата — строка в
    формате 'YYYY-MM-DD'. Возвращает список серий; каждая серия — список
    кортежей (дата, действие), отсортированный по дате, при этом серии
    упорядочены по дате их первого дня.

    Небольшие разрывы (1-2 дня) группируются с соседями, чтобы не разбивать
    действия на слишком мелкие серии.
    """
    ordered = sorted(actions_by_day)

    def to_date_tuple(date_str):
        parts = date_str.split('-')
        return (int(parts[0]), int(parts[1]), int(parts[2]))

    grouped = collections.defaultdict(list)
    for date_str, action in ordered:
        grouped[to_date_tuple(date_str)].append((date_str, action))

    series = []
    for date_tuple in sorted(grouped):
        series.append(sorted(grouped[date_tuple]))

    return series


def merge_nearby_series(series):
    """Объединяет серии, разорванные небольшим перерывом в один-два дня.

    Если между концом одной серии и началом следующей разрыв составляет
    один или два дня, серии сливаются в одну.
    """
    merged = []
    for series_entry in series:
        if merged and (to_date_tuple(series_entry[0][0]) -
                       to_date_tuple(merged[-1][-1][0])) <= 2:
            merged[-1].extend(series_entry)
        else:
            merged.append(list(series_entry))
    return merged


def calculate_loan_series(loan_records):
    """Формирует серии дней с действиями по каждой выдаче.

    loan_records — список кортежей (дата, тип, книга, друг), где тип —
    'issue' или 'return'. Возвращает список серий, отсортированный по дате
    первого действия в каждой серии.
    """
    grouped = collections.defaultdict(list)
    for record in loan_records:
        date_str, action_type, book, friend = record
        grouped[date_str].append((date_str, action_type, book, friend))

    series = []
    for date_tuple in sorted(grouped):
        entries = grouped[date_str]
        book_actions = collections.defaultdict(list)
        for entry in entries:
            book_actions[entry[2]].append(entry)

        merged = []
        for book in sorted(book_actions):
            book_entries = book_actions[book]
            if merged and (to_date_tuple(book_entries[0][0]) -
                           to_date_tuple(merged[-1][-1][0])) <= 2:
                merged[-1].extend(book_entries)
            else:
                merged.append(list(book_entries))
        if merged:
            series.append(merged)

    return series
