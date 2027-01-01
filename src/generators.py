from typing import Any, Iterator


def filter_by_currency(transactions: list[dict[str, Any]], currency_code: str) -> Iterator[dict[str, Any]]:
    """Функция фильтрации транзакций по валюте."""
    for transaction in transactions:
        if transaction["operationAmount"]["currency"]["code"] == currency_code:
            yield transaction


def transaction_descriptions(transactions: list[dict[str, Any]]) -> Iterator[str]:
    """Генератор описаний транзакций."""
    for transaction in transactions:
        yield transaction["description"]


def card_number_generator(start: int, stop: int) -> Iterator[str]:
    """Генератор номеров карт в заданном диапазоне."""
    for num in range(start, stop + 1):
        card = f"{num:016d}"  # 16 цифр с ведущими нулями
        yield f"{card[:4]} {card[4:8]} {card[8:12]} {card[12:16]}"
