import json
from pathlib import Path
from unittest.mock import MagicMock, mock_open, patch

from src.utils import read_json_file


def test_read_json_file_valid(tmp_path: Path) -> None:
    """Чтение корректного JSON-файла со списком."""
    file = tmp_path / "operations.json"
    data = [{"id": 1, "state": "EXECUTED"}, {"id": 2, "state": "CANCELED"}]
    file.write_text(json.dumps(data), encoding="utf-8")

    result = read_json_file(file)
    assert result == data
    assert isinstance(result, list)


def test_read_json_file_not_found() -> None:
    """Несуществующий файл возвращает пустой список."""
    result = read_json_file("data/nonexistent.json")
    assert result == []


def test_read_json_file_empty(tmp_path: Path) -> None:
    """Пустой файл возвращает пустой список."""
    file = tmp_path / "empty.json"
    file.write_text("", encoding="utf-8")

    result = read_json_file(file)
    assert result == []


def test_read_json_file_not_a_list(tmp_path: Path) -> None:
    """JSON, содержащий не список, возвращает пустой список."""
    file = tmp_path / "not_list.json"
    file.write_text(json.dumps({"a": 1}), encoding="utf-8")

    result = read_json_file(file)
    assert result == []


def test_read_json_file_invalid_json(tmp_path: Path) -> None:
    """Битый JSON возвращает пустой список."""
    file = tmp_path / "broken.json"
    file.write_text("{не json", encoding="utf-8")

    result = read_json_file(file)
    assert result == []


@patch("builtins.open", new_callable=mock_open, read_data='[{"id": 1}]')
@patch("src.utils.json.load")
def test_read_json_file_with_mock(mock_json_load: MagicMock, mock_open_file: MagicMock) -> None:
    """Чтение JSON через mock/patch (требование критериев)."""
    mock_json_load.return_value = [{"id": 1}]

    result = read_json_file("fake_path.json")
    assert result == [{"id": 1}]
    mock_json_load.assert_called_once()
