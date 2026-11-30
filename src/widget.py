from datetime import datetime

from src.masks.get_mask_account import get_mask_account
from src.masks.get_mask_card_number import get_mask_card_number


def mask_account_card(account_card_type: str) -> str:
    """Функция обработки информации как о картах, так и о счетах"""
    parts = account_card_type.split()
    title = " ".join(parts[:-1])
    number = parts[-1]

    if "счет" in account_card_type.lower() or "счёт" in account_card_type.lower():
        return f"{title} {get_mask_account(number)}"

    return f"{title} {get_mask_card_number(number)}"


def get_date(date_string: str) -> str:
    """Функция, преобразует ISO-формат даты в формат ДД.ММ.ГГГГ."""
    dt = datetime.fromisoformat(date_string)
    date_part = str(dt)[:10]
    year, month, day = date_part.split("-")
    return f"{day}.{month}.{year}"
