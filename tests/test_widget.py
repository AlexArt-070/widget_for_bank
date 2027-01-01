import pytest
from src.widget import get_date, mask_account_card


@pytest.mark.parametrize(
    "input_data, expected",
    [
        ("Visa Platinum 7000792289606361", "Visa Platinum 7000 79** **** 6361"),
        ("Maestro 1596837868705199", "Maestro 1596 83** **** 5199"),
        ("Счет 73654108430135874305", "Счет **4305"),
        ("Счёт 73654108430135874305", "Счёт **4305"),
    ],
)
def test_mask_account_card(input_data: str, expected: str) -> None:
    """Тестирование правильного распознавания карты и счета."""
    assert mask_account_card(input_data) == expected


def test_mask_account_card_invalid_input() -> None:
    """Тестирование устойчивости к некорректному вводу."""
    # Ввод только одного слова (нет номера)
    assert mask_account_card("Visa") == "Ошибка: некорректный формат ввода"
    # Пустая строка
    assert mask_account_card("") == "Ошибка: некорректный формат ввода"


@pytest.mark.parametrize(
    "date_string, expected",
    [
        ("2024-03-11T02:26:18.671407", "11.03.2024"),
        ("2019-07-03T18:35:29.512364", "03.07.2019"),
        ("2018-06-30T02:08:58.425572", "30.06.2018"),
    ],
)
def test_get_date(date_string: str, expected: str) -> None:
    """Тестирование правильности преобразования даты."""
    assert get_date(date_string) == expected


def test_get_date_invalid_input() -> None:
    """Тестирование устойчивости к некорректному формату даты."""
    assert get_date("привет") == "Ошибка: некорректный формат даты"
    assert get_date("2024-13-45") == "Ошибка: некорректный формат даты"
