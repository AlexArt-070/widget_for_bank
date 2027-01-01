import pytest
from src.processing import filter_by_state, sort_by_date


@pytest.fixture
def sample_operations() -> list[dict]:
    """Фикстура с тестовыми данными (список операций)."""
    return [
        {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T18:35:29.512364"},
        {"id": 939719570, "state": "EXECUTED", "date": "2018-06-30T02:08:58.425572"},
        {"id": 594226727, "state": "CANCELED", "date": "2018-09-12T21:27:25.241689"},
        {"id": 615064591, "state": "CANCELED", "date": "2018-10-14T08:21:33.419441"},
    ]


def test_filter_by_state_default(sample_operations: list[dict]) -> None:
    """Тестирование фильтрации по умолчанию (EXECUTED)."""
    result = filter_by_state(sample_operations)
    assert len(result) == 2
    assert all(op["state"] == "EXECUTED" for op in result)


@pytest.mark.parametrize("state", ["EXECUTED", "CANCELED", "PENDING"])
def test_filter_by_state_parametrize(sample_operations: list[dict], state: str) -> None:
    """Параметризация для различных статусов."""
    result = filter_by_state(sample_operations, state)
    # Проверяем, что в результате все операции имеют нужный статус
    assert all(op["state"] == state for op in result)


def test_sort_by_date_default(sample_operations: list[dict]) -> None:
    """Тестирование сортировки по умолчанию (по убыванию)."""
    result = sort_by_date(sample_operations)
    # Проверяем, что даты идут по убыванию
    assert result[0]["date"] == "2019-07-03T18:35:29.512364"
    assert result[-1]["date"] == "2018-06-30T02:08:58.425572"


def test_sort_by_date_ascending(sample_operations: list[dict]) -> None:
    """Тестирование сортировки по возрастанию."""
    result = sort_by_date(sample_operations, reverse=False)
    # Проверяем, что даты идут по возрастанию
    assert result[0]["date"] == "2018-06-30T02:08:58.425572"
    assert result[-1]["date"] == "2019-07-03T18:35:29.512364"
