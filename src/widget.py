from datetime import datetime

from src.masks import get_mask_account, get_mask_card_number


def mask_account_card(account_card_type: str) -> str:
    """Функция обработки информации как о картах, так и о счетах"""
    parts = account_card_type.split()

    if len(parts) < 2:
        return "Ошибка: некорректный формат ввода"

    title = " ".join(parts[:-1])
    number = parts[-1]

    if "счет" in account_card_type.lower() or "счёт" in account_card_type.lower():
        return f"{title} {get_mask_account(number)}"

    return f"{title} {get_mask_card_number(number)}"


def get_date(date_string: str) -> str:
    """Функция преобразует ISO-формат даты в формат ДД.ММ.ГГГГ."""
    try:
        dt = datetime.fromisoformat(date_string)
        return dt.strftime("%d.%m.%Y")
    except ValueError:
        return "Ошибка: некорректный формат даты"
