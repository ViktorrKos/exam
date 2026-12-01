import calendar


class MonthNotFoundError(ValueError):
    """Виключення: місяця з такою назвою не існує."""


MONTHS = {
    "січень": 1, "лютий": 2, "березень": 3, "квітень": 4,
    "травень": 5, "червень": 6, "липень": 7, "серпень": 8,
    "вересень": 9, "жовтень": 10, "листопад": 11, "грудень": 12,
}


def days_in_month(name, year=None):
    if not isinstance(name, str) or not name.strip():
        raise MonthNotFoundError("Назва місяця не задана")

    key = name.strip().lower()
    if key not in MONTHS:
        raise MonthNotFoundError(f"Місяця '{name}' не існує")

    if year is None:
        year = 2025          # невисокосний рік -> лютий = 28
    return calendar.monthrange(int(year), MONTHS[key])[1]