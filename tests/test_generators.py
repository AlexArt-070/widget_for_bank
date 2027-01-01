import pytest
from src.generators import (
    card_number_generator,
    filter_by_currency,
    transaction_descriptions,
)


@pytest.fixture
def sample_transactions() -> list[dict]:
    """Фикстура с тестовыми транзакциями."""
    return [
        {
            "id": 939719570,
            "state": "EXECUTED",
            "date": "2018-06-30T02:08:58.425572",
            "operationAmount": {
                "amount": "9824.07",
                "currency": {"name": "USD", "code": "USD"},
            },
            "description": "Перевод организации",
        },
        {
            "id": 142264268,
            "state": "EXECUTED",
            "date": "2019-04-04T23:20:05.206878",
            "operationAmount": {
                "amount": "79114.93",
                "currency": {"name": "USD", "code": "USD"},
            },
            "description": "Перевод со счета на счет",
        },
        {
            "id": 873106923,
            "state": "EXECUTED",
            "date": "2019-03-23T01:09:46.296404",
            "operationAmount": {
                "amount": "43318.34",
                "currency": {"name": "руб.", "code": "RUB"},
            },
            "description": "Перевод со счета на счет",
        },
        {
            "id": 594226727,
            "state": "CANCELED",
            "date": "2018-09-12T21:27:25.241689",
            "operationAmount": {
                "amount": "67314.70",
                "currency": {"name": "руб.", "code": "RUB"},
            },
            "description": "Перевод организации",
        },
    ]


def test_filter_by_currency(sample_transactions: list[dict]) -> None:
    """Тест фильтрации по валюте USD."""
    result = list(filter_by_currency(sample_transactions, "USD"))
    assert len(result) == 2
    assert all(t["operationAmount"]["currency"]["code"] == "USD" for t in result)


def test_filter_by_currency_empty(sample_transactions: list[dict]) -> None:
    """Тест: нет транзакций с такой валютой."""
    result = list(filter_by_currency(sample_transactions, "EUR"))
    assert result == []


@pytest.mark.parametrize(
    "currency_code, expected_count",
    [
        ("USD", 2),
        ("RUB", 2),
        ("EUR", 0),
    ],
)


def test_filter_by_currency_parametrize(
    sample_transactions: list[dict],
    currency_code: str,
    expected_count: int,
) -> None:
    """Параметризованный тест фильтрации."""
    result = list(filter_by_currency(sample_transactions, currency_code))
    assert len(result) == expected_count


def test_transaction_descriptions(sample_transactions: list[dict]) -> None:
    """Тест генератора описаний."""
    result = list(transaction_descriptions(sample_transactions))
    assert result == [
        "Перевод организации",
        "Перевод со счета на счет",
        "Перевод со счета на счет",
        "Перевод организации",
    ]


def test_transaction_descriptions_empty() -> None:
    """Тест пустого списка."""
    result = list(transaction_descriptions([]))
    assert result == []


def test_card_number_generator() -> None:
    """Тест генератора номеров карт."""
    result = list(card_number_generator(1, 5))
    assert result == [
        "0000 0000 0000 0001",
        "0000 0000 0000 0002",
        "0000 0000 0000 0003",
        "0000 0000 0000 0004",
        "0000 0000 0000 0005",
    ]


def test_card_number_generator_single() -> None:
    """Тест генератора для одного числа."""
    result = list(card_number_generator(10, 10))
    assert result == ["0000 0000 0000 0010"]


def test_card_number_generator_large() -> None:
    """Тест генератора на большом диапазоне (проверка формата)."""
    result = list(card_number_generator(9999, 9999))
    assert result == ["0000 0000 0000 9999"]
