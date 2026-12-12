# === Stage 19: Статусы записей ===
# Project: LibraryLoans
"""LibraryLoans: статусы жизненного цикла книги и допустимые переходы.

Этап 19 из 90. Самодостаточный модуль: определения статусов и правил
переходов между ними. Используется только стандартная библиотека.
"""


class BookStatus:
    """Набор возможных статусов книги в домашней библиотеке."""

    AVAILABLE = "available"
    LOANED = "loaned"
    RETURNED = "returned"
    LOST = "lost"

    ALL = (AVAILABLE, LOANED, RETURNED, LOST)


class TransitionRule:
    """Правило допустимого перехода между статусами книги."""

    def __init__(self, from_status, to_status, action):
        self.from_status = from_status
        self.to_status = to_status
        self.action = action

    def is_allowed(self, current, target):
        return current == self.from_status and target == self.to_status

    def __repr__(self):
        return f"TransitionRule({self.from_status} -> {self.to_status})"


BOOK_TRANSITIONS = [
    TransitionRule(BookStatus.AVAILABLE, BookStatus.LOANED, "выдать"),
    TransitionRule(BookStatus.LOANED, BookStatus.RETURNED, "вернуть"),
    TransitionRule(BookStatus.LOANED, BookStatus.LOST, "потеряна"),
    TransitionRule(BookStatus.RETURNED, BookStatus.AVAILABLE, "доступна снова"),
    TransitionRule(BookStatus.LOST, BookStatus.RETURNED, "найдена"),
]


def is_transition_allowed(current_status, target_status):
    """Проверка допустимости перехода между статусами книги."""
    for rule in BOOK_TRANSITIONS:
        if rule.is_allowed(current_status, target_status):
            return True
    return False


def describe_transition(current_status, target_status):
    """Описание допустимого перехода или сообщение об ошибке."""
    for rule in BOOK_TRANSITIONS:
        if rule.is_allowed(current_status, target_status):
            return f"Допустим: {current_status} -> {target_status} ({rule.action})"
    return f"Недопустим: {current_status} -> {target_status}"
