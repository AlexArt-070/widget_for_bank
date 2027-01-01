import pytest
from src.masks import get_mask_account, get_mask_card_number


@pytest.mark.parametrize(
    "card_number, expected",
    [
        ("7000792289606361", "7000 79** **** 6361"),
        ("1596837868705199", "1596 83** **** 5199"),
        ("1234", "1234 ** **** 1234"),
    ],
)
def test_get_mask_card_number(card_number: str, expected: str) -> None:
    """Тестирование правильности маскирования номера карты."""
    assert get_mask_card_number(card_number) == expected


@pytest.mark.parametrize(
    "account_number, expected",
    [
        ("73654108430135874305", "**4305"),
        ("64686473678894779589", "**9589"),
        ("1234", "**1234"),
    ],
)
def test_get_mask_account(account_number: str, expected: str) -> None:
    """Тестирование правильности маскирования номера счета."""
    assert get_mask_account(account_number) == expected
