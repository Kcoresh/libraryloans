# === Stage 26: Аномальные значения ===
# Project: LibraryLoans
"""LibraryLoans etape26: простой статистический метод выявления аномалий.

Модуль самодостаточен, работает со списком числовых значений и находит
отклонения с помощью метода «среднее плюс-минус k стандартных отклонений».
"""

from statistics import mean, stdev


DEFAULT_K = 2.0


def is_outlier(value, values, k=DEFAULT_K):
    """Возвращает True, если value лежит за пределами k сигм."""
    if len(values) < 2:
        return False
    avg = mean(values)
    std = stdev(values)
    if std == 0:
        return False
    return value < avg - k * std or value > avg + k * std


def find_outliers(values, k=DEFAULT_K):
    """Возвращает индексы аномальных значений в переданном списке."""
    if len(values) < 2:
        return []
    avg = mean(values)
    std = stdev(values)
    if std == 0:
        return []
    return [
        i for i, value in enumerate(values) if is_outlier(value, values, k)
    ]


def find_outliers_with_info(values, k=DEFAULT_K):
    """Возвращает список кортежей (индекс, значение, отклонение в сигмах)."""
    if len(values) < 2:
        return []
    avg = mean(values)
    std = stdev(values)
    if std == 0:
        return []
    result = []
    for i, value in enumerate(values):
        z = (value - avg) / std
        if abs(z) > k:
            result.append((i, value, z))
    return result
